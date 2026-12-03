"""Open-data connectors. Every connector returns a tidy long frame
(iso3, country, year, value) plus a provenance record, and is cached on disk."""
from __future__ import annotations

import datetime as dt
import hashlib
import io
import logging
import os
from pathlib import Path

import pandas as pd
import requests

log = logging.getLogger(__name__)

CACHE = Path(os.environ.get("RESEARCH_ENGINE_CACHE", Path.home() / ".cache" / "research-engine"))
UA = {"User-Agent": "research-engine/0.1 (open-data research; https://github.com/ketu98/research-engine)"}


def http_get(url: str, params: dict | None = None, *, binary: bool = False, ttl_days: float = 7,
             headers: dict | None = None, timeout: int = 120):
    """GET with an on-disk cache (default 7 days)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1((url + repr(sorted((params or {}).items()))).encode()).hexdigest()
    path = CACHE / key
    if path.exists() and (dt.datetime.now().timestamp() - path.stat().st_mtime) < ttl_days * 86400:
        data = path.read_bytes()
    else:
        import time
        last = None
        for attempt in range(4):  # public data APIs are sometimes slow: retry with growing waits
            try:
                r = requests.get(url, params=params, headers={**UA, **(headers or {})},
                                 timeout=(20, min(timeout, 90)))
                if r.status_code in (429, 500, 502, 503, 504):
                    raise requests.HTTPError(f"HTTP {r.status_code}", response=r)
                r.raise_for_status()
                data = r.content
                path.write_bytes(data)
                break
            except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as e:
                last = e
                if isinstance(e, requests.HTTPError) and e.response is not None and e.response.status_code < 429:
                    raise
                if attempt < 3:
                    log.info("Retrying %s in %ss (%s)", url.split("?")[0], 15 * 2 ** attempt, type(e).__name__)
                    time.sleep(15 * 2 ** attempt)
        else:
            raise last
    return data if binary else data.decode("utf-8", errors="replace")


def _prov(source: str, url: str, licence: str, **extra) -> dict:
    return {"source": source, "url": url, "licence": licence,
            "retrieved": dt.datetime.now().isoformat(timespec="seconds"), **extra}


# ---------------------------------------------------------------- Our World in Data
OWID_URLS = {
    "co2": "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv",
    "energy": "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv",
}


def fetch_owid(ind: dict, countries: list[str], years: list[int]):
    url = OWID_URLS.get(ind.get("dataset", "co2"), ind.get("url"))
    df = pd.read_csv(io.BytesIO(http_get(url, binary=True)))
    df = df[df["iso_code"].isin(countries) & df["year"].between(*years)]
    out = df[["iso_code", "country", "year", ind["code"]]].rename(
        columns={"iso_code": "iso3", ind["code"]: "value"}).dropna(subset=["value"])
    return out, _prov("Our World in Data", url, "CC BY 4.0", column=ind["code"])


# ---------------------------------------------------------------- World Bank WDI
def fetch_worldbank(ind: dict, countries: list[str], years: list[int]):
    url = f"https://api.worldbank.org/v2/country/{';'.join(countries)}/indicator/{ind['code']}"
    js = __import__("json").loads(http_get(url, {"format": "json", "date": f"{years[0]}:{years[1]}",
                                                 "per_page": 20000}))
    rows = [{"iso3": r["countryiso3code"], "country": r["country"]["value"], "year": int(r["date"]),
             "value": r["value"]} for r in (js[1] if len(js) > 1 and js[1] else []) if r["value"] is not None]
    return pd.DataFrame(rows, columns=["iso3", "country", "year", "value"]), \
        _prov("World Bank WDI", url, "CC BY 4.0", indicator=ind["code"])


# ---------------------------------------------------------------- IMF DataMapper
def fetch_imf(ind: dict, countries: list[str], years: list[int]):
    url = f"https://www.imf.org/external/datamapper/api/v1/{ind['code']}/{'/'.join(countries)}"
    js = __import__("json").loads(http_get(url))
    vals = js.get("values", {}).get(ind["code"], {})
    rows = [{"iso3": c, "country": c, "year": int(y), "value": v}
            for c, series in vals.items() for y, v in series.items()
            if v is not None and years[0] <= int(y) <= years[1]]
    return pd.DataFrame(rows, columns=["iso3", "country", "year", "value"]), \
        _prov("IMF DataMapper (WEO)", url, "IMF terms of use", indicator=ind["code"])


# ---------------------------------------------------------------- OECD SDMX
def fetch_oecd(ind: dict, countries: list[str], years: list[int]):
    """ind: {flow: 'OECD.SDD.NAD,DSD_NAMAIN1@DF_QNA,1.0', key: 'Q..B1GQ....', area_col: 'REF_AREA'}"""
    url = f"https://sdmx.oecd.org/public/rest/data/{ind['flow']}/{ind.get('key', 'all')}"
    text = http_get(url, {"startPeriod": years[0], "endPeriod": years[1], "format": "csvfilewithlabels"})
    df = pd.read_csv(io.StringIO(text))
    area = ind.get("area_col", "REF_AREA")
    df = df[df[area].isin(countries)]
    df["year"] = df["TIME_PERIOD"].astype(str).str[:4].astype(int)
    out = df.groupby([area, "year"], as_index=False)["OBS_VALUE"].mean()
    out = out.rename(columns={area: "iso3", "OBS_VALUE": "value"})
    out["country"] = out["iso3"]
    return out[["iso3", "country", "year", "value"]], _prov("OECD Data Explorer", url, "OECD terms", flow=ind["flow"])


# ---------------------------------------------------------------- data.gov.in (India)
def fetch_datagovin(ind: dict, countries: list[str], years: list[int], api_key: str | None = None):
    """ind: {resource_id, year_field, value_field, filters: {field: value}, aggregate: sum|mean}"""
    if not api_key:
        raise RuntimeError("data.gov.in needs a free API key in env DATA_GOV_IN_API_KEY")
    url = f"https://api.data.gov.in/resource/{ind['resource_id']}"
    params = {"api-key": api_key, "format": "json", "limit": 10000}
    for k, v in (ind.get("filters") or {}).items():
        params[f"filters[{k}]"] = v
    recs = __import__("json").loads(http_get(url, params)).get("records", [])
    df = pd.DataFrame(recs)
    df["year"] = pd.to_numeric(df[ind["year_field"]].astype(str).str[:4], errors="coerce")
    df["value"] = pd.to_numeric(df[ind["value_field"]], errors="coerce")
    df = df.dropna(subset=["year", "value"]).groupby("year", as_index=False)["value"].agg(ind.get("aggregate", "sum"))
    df["iso3"], df["country"] = "IND", "India"
    df = df[df["year"].between(*years)]
    return df[["iso3", "country", "year", "value"]], _prov("Open Government Data Platform India", url,
                                                          "GODL-India", resource_id=ind["resource_id"])


# ---------------------------------------------------------------- generic tabular files (CSV URL / Kaggle / HF)
def _tabular(df: pd.DataFrame, ind: dict, countries, years):
    c, y, v = ind.get("country_col", "iso3"), ind.get("year_col", "year"), ind.get("value_col", "value")
    df = df.rename(columns={c: "iso3", y: "year", v: "value"})
    if "country" not in df:
        df["country"] = df["iso3"]
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df = df.dropna(subset=["year", "value"])
    if countries and df["iso3"].isin(countries).any():
        df = df[df["iso3"].isin(countries)]
    return df[df["year"].between(*years)][["iso3", "country", "year", "value"]]


def fetch_csv_url(ind: dict, countries, years):
    df = pd.read_csv(io.BytesIO(http_get(ind["url"], binary=True)))
    return _tabular(df, ind, countries, years), _prov("CSV", ind["url"], ind.get("licence", "see source"))


def fetch_kaggle(ind: dict, countries, years):
    """ind: {dataset: 'owner/name', file: 'x.csv', country_col, year_col, value_col}. Needs ~/.kaggle/kaggle.json."""
    from kaggle.api.kaggle_api_extended import KaggleApi  # optional dependency
    api = KaggleApi()
    api.authenticate()
    dest = CACHE / "kaggle" / ind["dataset"].replace("/", "__")
    api.dataset_download_file(ind["dataset"], ind["file"], path=str(dest), quiet=True)
    f = next(dest.glob(ind["file"] + "*"))
    df = pd.read_csv(f, compression="zip" if f.suffix == ".zip" else None)
    return _tabular(df, ind, countries, years), _prov("Kaggle", f"https://www.kaggle.com/datasets/{ind['dataset']}",
                                                      "see dataset page")


def fetch_huggingface(ind: dict, countries, years):
    """ind: {repo: 'owner/name', file: 'data.csv', ...cols}"""
    from huggingface_hub import hf_hub_download  # optional dependency
    p = hf_hub_download(ind["repo"], ind["file"], repo_type="dataset", cache_dir=str(CACHE / "hf"))
    df = pd.read_parquet(p) if p.endswith(".parquet") else pd.read_csv(p)
    return _tabular(df, ind, countries, years), _prov("Hugging Face", f"https://huggingface.co/datasets/{ind['repo']}",
                                                      "see dataset card")


FETCHERS = {"owid": fetch_owid, "worldbank": fetch_worldbank, "imf": fetch_imf, "oecd": fetch_oecd,
            "datagovin": fetch_datagovin, "csv_url": fetch_csv_url, "kaggle": fetch_kaggle,
            "huggingface": fetch_huggingface}


class NoData(Exception):
    pass


DOWN_SOURCES: set[str] = set()  # sources that timed out in this process; skipped for the rest of the run


def fetch_all(plan: dict, run: Path, cfg: dict) -> tuple[pd.DataFrame, list[dict]]:
    """Fetch every indicator in the plan; save raw files + provenance; return the long panel."""
    from ..config import secret
    countries = [plan["focus_country"]] + [c for c in plan["comparators"] if c != plan["focus_country"]]
    years = plan["years"]
    frames, provenance = [], []
    for ind in plan["indicators"]:
        src = ind["source"]
        if src in DOWN_SOURCES:
            log.warning("Skipping %s: source '%s' is not responding in this run", ind["id"], src)
            provenance.append({"indicator": ind["id"], "status": "failed", "error": f"{src} unavailable"})
            continue
        try:
            kw = {"api_key": secret(cfg, "data_gov_in")} if src == "datagovin" else {}
            df, prov = FETCHERS[src](ind, countries, years, **kw)
        except Exception as e:  # keep going: a study can survive one missing indicator
            log.warning("Indicator %s (%s:%s) failed: %s", ind["id"], src, ind.get("code"), e)
            if isinstance(e, (requests.ConnectionError, requests.Timeout)) or "timed out" in str(e).lower():
                DOWN_SOURCES.add(src)
            provenance.append({"indicator": ind["id"], "status": "failed", "error": str(e)})
            continue
        if df.empty:
            log.warning("Indicator %s returned no data", ind["id"])
            provenance.append({"indicator": ind["id"], "status": "empty", **prov})
            continue
        df = df.assign(indicator=ind["id"])
        df.to_csv(run / "data" / "raw" / f"{ind['id']}__{src}.csv", index=False)
        provenance.append({"indicator": ind["id"], "label": ind["label"], "unit": ind.get("unit", ""),
                           "status": "ok", "rows": len(df), "years": [int(df.year.min()), int(df.year.max())],
                           **prov})
        frames.append(df)
        log.info("Fetched %-16s %5d rows from %s", ind["id"], len(df), prov["source"])
    if not frames:
        raise NoData("No data could be fetched for any indicator (the data source may be down).")
    long = pd.concat(frames, ignore_index=True)
    return long, provenance

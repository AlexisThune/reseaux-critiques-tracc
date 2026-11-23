"""Download raw datasets declared in config/sources.yaml into data/raw/."""

from pathlib import Path

import requests

from convergence import config

SNCF_RFN_URL = (
    "https://ressources.data.sncf.com/api/explore/v2.1/catalog/datasets/"
    "formes-des-lignes-du-rfn/exports/geojson"
)
EMODNET_WFS = "https://ows.emodnet-humanactivities.eu/wfs"


def _bbox(margin: float = 0.1) -> tuple[float, float, float, float]:
    lon0, lat0, lon1, lat1 = config.study()["zone"]["bbox_wgs84"]
    return lon0 - margin, lat0 - margin, lon1 + margin, lat1 + margin


def _get(url: str, dest: Path, params: dict | None = None, force: bool = False) -> Path:
    if dest.exists() and not force:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, params=params, timeout=300)
    r.raise_for_status()
    dest.write_bytes(r.content)
    return dest


def rail(force: bool = False) -> Path:
    """French national rail network lines (whole country, clipped later)."""
    return _get(SNCF_RFN_URL, config.DATA_RAW / "sncf_lignes_rfn.geojson", force=force)


def cables(force: bool = False) -> Path:
    """SHOM submarine telecom cables (EMODnet WFS) around the study area."""
    lon0, lat0, lon1, lat1 = _bbox(margin=0.3)
    params = {
        "service": "WFS",
        "version": "2.0.0",
        "request": "GetFeature",
        "typeNames": "emodnet:shomcables",
        "outputFormat": "application/json",
        "srsName": "EPSG:4326",
        "bbox": f"{lon0},{lat0},{lon1},{lat1},EPSG:4326",
    }
    return _get(EMODNET_WFS, config.DATA_RAW / "shom_cables.geojson", params, force)


def all_sources(force: bool = False) -> list[Path]:
    return [rail(force), cables(force)]

"""Load and clean network layers (rail, submarine cables).

Electricity is deliberately absent: RTE withdrew the geometry of its assets from open
data for public-security reasons, and this project does not reconstruct it (see README).
"""

import geopandas as gpd
from shapely.geometry import Point, box

from convergence import config, download


def study_area(crs: str | None = None) -> gpd.GeoDataFrame:
    s = config.study()
    area = gpd.GeoDataFrame(geometry=[box(*s["zone"]["bbox_wgs84"])], crs="EPSG:4326")
    return area.to_crs(crs or s["crs"]["work"])


def rail() -> gpd.GeoDataFrame:
    crs = config.study()["crs"]["work"]
    lines = gpd.read_file(download.rail()).to_crs(crs)
    lines = gpd.clip(lines, study_area(crs))
    return lines[~lines.geometry.is_empty].reset_index(drop=True)


def cables() -> gpd.GeoDataFrame:
    crs = config.study()["crs"]["work"]
    return gpd.read_file(download.cables()).to_crs(crs)


def landing_clusters(cables_gdf: gpd.GeoDataFrame, radius_m: float = 300) -> gpd.GeoDataFrame:
    """Group cable endpoints located inside the study area into landing clusters.

    A cluster is an approximate landing zone inferred from route geometry only.
    """
    area = study_area(cables_gdf.crs).geometry.iloc[0]
    ends = []
    for geom in cables_gdf.geometry:
        for line in getattr(geom, "geoms", [geom]):
            ends += [Point(line.coords[0]), Point(line.coords[-1])]
    pts = gpd.GeoDataFrame(geometry=ends, crs=cables_gdf.crs)
    pts = pts[pts.within(area)]
    if pts.empty:
        return gpd.GeoDataFrame({"n_endpoints": []}, geometry=[], crs=cables_gdf.crs)
    zones = pts.buffer(radius_m).union_all()
    zones = list(getattr(zones, "geoms", [zones]))
    out = gpd.GeoDataFrame(geometry=zones, crs=cables_gdf.crs)
    out["n_endpoints"] = [int(pts.within(z).sum()) for z in out.geometry]
    out["geometry"] = out.centroid
    return out.sort_values("n_endpoints", ascending=False).reset_index(drop=True)

"""Quality-control maps (local only, written to outputs/qa/, never published)."""

from pathlib import Path

import contextily as cx
import folium
import geopandas as gpd
import matplotlib.pyplot as plt

from convergence import config, networks

QA_DIR = config.OUTPUTS / "qa"
ESRI = "https://server.arcgisonline.com/ArcGIS/rest/services/{}/MapServer/tile/{{z}}/{{y}}/{{x}}"


def _layers() -> dict[str, tuple[gpd.GeoDataFrame, str]]:
    cab = networks.cables()
    return {
        "Zone d'étude": (networks.study_area(), "#ffffff"),
        "Rail (SNCF Réseau)": (networks.rail(), "#f2b134"),
        "Câbles sous-marins (SHOM)": (cab, "#29b6f6"),
        "Atterrissements déduits": (networks.landing_clusters(cab), "#ff5252"),
    }


def networks_map() -> list[Path]:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    layers = _layers()

    lon0, lat0, lon1, lat1 = networks.study_area(4326).total_bounds
    m = folium.Map(tiles=None)
    m.fit_bounds([[lat0, lon0], [lat1, lon1]])
    # Esri tiles only: OSM tiles refuse requests from local files / editor previews
    # (no Referer header) and CARTO now requires an API key.
    folium.TileLayer(
        ESRI.format("World_Imagery"), attr="Esri World Imagery", name="Satellite"
    ).add_to(m)
    folium.TileLayer(
        ESRI.format("World_Topo_Map"), attr="Esri World Topo Map", name="Plan", show=False
    ).add_to(m)
    for name, (gdf, color) in layers.items():
        web = gdf.to_crs(4326)
        if name == "Zone d'étude":
            style = {"color": color, "fill": False, "weight": 2, "dashArray": "6"}
            folium.GeoJson(web, name=name, style_function=lambda _, s=style: s).add_to(m)
        elif web.geom_type.iloc[0] == "Point":
            fg = folium.FeatureGroup(name=name)
            for _, r in web.iterrows():
                folium.CircleMarker(
                    [r.geometry.y, r.geometry.x],
                    radius=4 + r["n_endpoints"] ** 0.5 * 2,
                    color=color,
                    fill=True,
                    tooltip=f"{r['n_endpoints']} extrémités de câbles",
                ).add_to(fg)
            fg.add_to(m)
        else:
            style = {"color": color, "weight": 2}
            folium.GeoJson(web, name=name, style_function=lambda _, s=style: s).add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)
    html = QA_DIR / "01_reseaux.html"
    m.save(html)

    fig, ax = plt.subplots(figsize=(10, 9))
    for name, (gdf, color) in layers.items():
        g = gdf.to_crs(3857)
        if name == "Zone d'étude":
            g.boundary.plot(ax=ax, color="white", linestyle="--", linewidth=1.5)
        elif g.geom_type.iloc[0] == "Point":
            g.plot(ax=ax, color=color, markersize=20 + g["n_endpoints"] * 8, label=name, zorder=5)
        else:
            g.plot(ax=ax, color=color, linewidth=1.5, label=name)
    ax.set_xlim(*networks.study_area(3857).total_bounds[[0, 2]])
    ax.set_ylim(*networks.study_area(3857).total_bounds[[1, 3]])
    cx.add_basemap(ax, source=cx.providers.Esri.WorldImagery, attribution_size=6)
    ax.legend(loc="lower left")
    ax.set_axis_off()
    png = QA_DIR / "01_reseaux.png"
    fig.savefig(png, dpi=110, bbox_inches="tight")
    plt.close(fig)
    return [html, png]

from convergence import config


def test_study_config_is_consistent():
    s = config.study()
    lon_min, lat_min, lon_max, lat_max = s["zone"]["bbox_wgs84"]
    assert lon_min < lon_max and lat_min < lat_max
    assert s["crs"]["work"] == "EPSG:2154"
    assert list(s["tracc"]["horizons"].values()) == sorted(s["tracc"]["horizons"].values())


def test_sources_have_required_fields():
    required = {"id", "theme", "producer", "url", "licence", "accessed", "verified"}
    for src in config.sources():
        assert required <= src.keys(), src.get("id")

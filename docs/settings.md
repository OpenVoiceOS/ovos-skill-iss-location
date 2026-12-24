# Settings

<!-- agent-hint
covers: settings keys and defaults, location config, map view
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/data-sources.md
-->

This page lists the settings of the skill and the location that it reads.

The settings file is usually `~/.config/mycroft/skills/ovos-skill-iss-location.openvoiceos/settings.json`. For example:

```json
{
  "geonames_user": "your_geonames_account"
}
```

## Keys

| Key | Default | What it does |
| :--- | :--- | :--- |
| `geonames_user` | `"jarbas"` | Account name for the GeoNames requests |
| `enable_gui` | `false` | Turns on the [map view](#map-view), which does not work at load |
| `map_style` | `"ortho"` | Map projection name that Basemap receives |
| `center_iss` | `true` | Centres the map on the station |
| `center_location` | `false` | Centres the map on your location, when `center_iss` is `false` |
| `iss_size` | `0.5` | Zoom of the station icon |
| `dpi` | `500` | Resolution of the map image |
| `iss_icon` | `gui/all/iss3.png` in the skill folder | Image file of the station icon |
| `iss_bg` | none | Image that the map view shows with the crew names |

With `map_style` set to `"cyl"`, the two centre keys have no effect.

## Your location

The pass prediction reads the latitude and longitude of the session, which by default come from `location.coordinate` in `mycroft.conf`. The city name in the answer comes from `location.city.name` in the `mycroft.conf` of the device that runs the skill, not from the session.

```json
{
  "location": {
    "city": {"name": "Lisbon"},
    "coordinate": {"latitude": 38.72, "longitude": -9.14}
  }
}
```

## Map view

Leave `enable_gui` at `false` and do not install the `gui` extra. The map view needs `matplotlib` and `basemap`, and the skill does not load with it:

| `matplotlib` and `basemap` | `enable_gui` in `settings.json` | Result when the skill loads |
| :--- | :--- | :--- |
| Not installed | any value | The skill loads and shows no map |
| Installed | no key | The load fails with `KeyError` |
| Installed | `true` | The load fails with `AttributeError` |
| Installed | `false` | The skill loads and shows no map |

The other map keys take effect only in the map view.

---
[← Prev](data-sources.md) · [Home](index.md)

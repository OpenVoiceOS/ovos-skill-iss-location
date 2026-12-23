# Data sources

<!-- agent-hint
covers: network services, data sent, failure answers
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/settings.md
-->

This page lists the services that the skill calls, and what you hear when one of them fails.

## Services

| Address | Used for | What it receives | Intents |
| :--- | :--- | :--- | :--- |
| `http://api.open-notify.org/iss-now.json` | Position of the station | The request only | position, crew, count |
| `http://api.open-notify.org/astros.json` | People in space | The request only | position, crew, count |
| `http://api.geonames.org/oceanJSON` | Ocean name | Position of the station, `geonames_user` | position, crew, count |
| `http://api.geonames.org/countryCodeJSON` | Country name, when there is no ocean name | Position of the station, `geonames_user` | position, crew, count |
| `https://celestrak.org/NORAD/elements/gp.php?GROUP=stations&FORMAT=tle` | Orbit data for the pass prediction | The request only | pass over you |

For a language other than English, the translation plugin also receives the place name.

The skill does not send your location to these services. It computes the pass over you on your device, with [Skyfield](https://rhodesmill.org/skyfield/).

The crew and count intents also call GeoNames, although their answers hold no place name.

## Failures

| What fails | What you hear |
| :--- | :--- |
| An open-notify request, or its answer is not valid | A line from `api_unavailable`: the skill cannot reach the tracking service |
| GeoNames answers, but with no ocean or country name | A position question gets a line from `location_unknown` |
| The first GeoNames request gets no answer, or one that is not JSON | The general skill error of the framework |
| The translation of the place name fails | The general skill error of the framework |
| The orbit data cannot be loaded | The general skill error of the framework |

The requests to open-notify and GeoNames set no timeout.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](settings.md)

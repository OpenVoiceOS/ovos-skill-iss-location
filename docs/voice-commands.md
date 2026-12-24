# Voice commands

<!-- agent-hint
covers: intents, answers, limits, languages
source: __init__.py, locale
generated: no
verify: python3 docs/check_examples.py
see: docs/data-sources.md
-->

This page lists what you can ask and what the skill answers. The sentences and answers come from the files in [`locale/`](../locale).

## Intents

| Intent file | What you ask | Dialog files of the answer |
| :--- | :--- | :--- |
| `where_iss.intent` | Where the station is | `location_current`, or `location_unknown` |
| `when_iss.intent` | When the station passes over you | `location_when`, then `visible_for` |
| `who_iss.intent` | Who is on board | `who` |
| `number_iss.intent` | How many people are on board | `number` |

A dialog file can hold several lines, so the wording of an answer varies.

### Position

The skill reads the position of the station and asks GeoNames for the name of the place below it. Over water, the name is "The" and the name of the ocean. Over land, it is the name of the country. When GeoNames gives neither, the answer comes from `location_unknown` and holds only the latitude and longitude.

For a language other than English, the skill translates the place name. It uses the translation plugin that `language.translation_module` selects in `mycroft.conf`. That plugin is not a dependency of the skill.

### Pass over you

The skill looks for a pass above your horizon in the next 24 hours. The answer gives the time until the station rises, the [configured city name](settings.md#your-location), and the length of the pass. The pass can be in daylight or behind cloud, so "visible" does not mean that you can see it.

Limits:

- Where the station does not rise within 24 hours, the skill cannot answer.
- The skill treats the first event that it finds as the rise. When the station is above the horizon as you ask, the times in the answer can be wrong.
- The skill does not refresh the orbit data that it downloads, so the predicted times become less accurate with time. To delete the old data, see [Data sources](data-sources.md#services).

### People on board

The names and the count include only the people whose craft is `ISS`. A question about all people in space gets the same answer as a question about the station.

## Languages

The table shows one sentence for the position and one for the crew, from the locale files.

| Language | Tag | Position | Crew |
| :--- | :--- | :--- | :--- |
| Portuguese (Portugal) | `pt-PT` | "onde está a estação espacial internacional" | "que astronautas estao na ISS" |
| Portuguese (Brazil) | `pt-BR` | "onde está a estação espacial agora" | "quem está na ISS" |
| Spanish (Colombia) | `es-CO` | "Dónde está la estación espacial" | "quien esta en la ISS" |
| French | `fr-FR` | "où est la station spatiale" | "quels astronautes sont sur l'ISS" |
| Italian | `it-IT` | "dicci qual è la posizione della ISS" | "quali astronauti ci sono sulla ISS" |
| German | `de-DE` | "Standort der ISS" | "welche Astronauten sind auf der ISS" |
| Dutch | `nl-NL` | "waar is het ruimtestation nu" | "wie is aan boord van het ruimtestation" |
| Danish | `da-DK` | "fortæl mig den internationale rumstationens placering" | "hvilke astronauter er på ISS" |
| Kabyle | `kab` | "anda tella ISS tura" | "anwa yellan deg ISS" |
| Hindi | `hi-IN` | not supported | not supported |
| Bengali | `bn-IN` | not supported | not supported |
| Marwari | `mwr` | not supported | not supported |
| Catalan | `ca-ES` | | |
| English | `en-US` | "where is the space station" | "who is on board the space station" |
| Spanish (Spain) | `es-ES` | | |
| Basque | `eu-ES` | | |
| Persian | `fa-IR` | | |
| Galician | `gl-ES` | | |
| Occitan | `oc-FR` | | |
| Polish | `pl-PL` | | |
| Russian | `ru-RU` | | |
| Swedish | `sv-SE` | | |

A row with empty cells is a supported language: read its sentences in `locale/<tag>/`. Translation goes through OVOS Localize.

The skill framework gives two more kinds of file to the intent engine. A `.blacklist` file holds words that stop a match, and some locales have them. Each locale has `where_iss.required` and `when_iss.required`, which list words of which one must occur in your sentence.

---
[Home](index.md) · [Next →](data-sources.md)

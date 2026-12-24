# ISS location skill

<!-- agent-hint
covers: install, example sentences, settings summary, documentation links
source: __init__.py, pyproject.toml, locale/en-US
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This OpenVoiceOS skill tells you where the International Space Station (ISS) is and who is on board. It also tells you when the station next rises above the horizon at your location.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-iss-location
```

The option is necessary: the stable release on PyPI requires `ovos-workshop` below 8.0.0, and these pages describe the prerelease.

The skill entry point is `ovos-skill-iss-location.openvoiceos`, in the group `ovos.plugin.skill`. The skill needs an internet connection.

## What to say

| You say | It answers, for example |
| :--- | :--- |
| "where is the space station" | "It's at {latitude} latitude {longitude} longitude, over {toponym}" |
| "tell me the space station location" | "The space station is at {latitude} latitude {longitude} longitude over {toponym}" |
| "which country is the ISS over" | "Over {toponym} at {latitude} latitude and {longitude} longitude" |
| "when will the ISS pass over my house" | "The space station will be at {toponym} in {duration}", then "It will be visible for {duration}" |
| "what time will the space station be overhead" | "The I S S will be over {toponym} in {duration}", then "You will be able to see it for {duration}" |
| "who is on board the space station" | "{people} are on board of the space station" |
| "how many people are on board the space station" | "there are {number} persons on board of the space station" |
| "how many people are in space" | "{number} persons are on board of the space station" |

The names and the count cover only the people on the ISS. "Visible" means above the horizon: the skill does not check for daylight or cloud.

## Settings

Set `geonames_user` to your own [GeoNames](https://www.geonames.org) account. The skill uses it to ask for the name of the place below the station. The default is the account `jarbas`.

Do not install the `gui` extra: the map view stops the skill from loading. [Settings](docs/settings.md#map-view) gives the details.

## Documentation

| Page | Contents |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | Intents, answers, limits and languages |
| [Data sources](docs/data-sources.md) | The services that the skill calls, and what happens when one fails |
| [Settings](docs/settings.md) | Each settings key, and your location |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | The ISS skill among the other fun and trivia skills |

## Related projects

- [ovos-workshop](https://github.com/OpenVoiceOS/ovos-workshop): the skill framework that the skill uses.
- [ovos-core](https://github.com/OpenVoiceOS/ovos-core): the assistant that loads and runs the skill.

## Credits

JarbasAl. The pass prediction code comes from [yuvadm/iss.guru](https://github.com/yuvadm/iss.guru).

## License

[Apache-2.0](LICENSE)

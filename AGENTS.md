# ovos-skill-iss-location

OpenVoiceOS skill that reports the position of the International Space Station, the people on board and the next pass over the user.

## Map

| Path | Contents |
| :--- | :--- |
| `__init__.py` | `ISSLocationSkill` with four intents, and `SatellitePredictions` for the pass |
| `locale/<tag>/` | `.intent`, `.dialog`, `.required`, `.blacklist` and `skill.json` files |
| `pyproject.toml` | Metadata, extras `gui` and `test`, the skill entry point |
| `version.py` | Version, written by the release workflow |
| `gui/`, `res/` | Station icons and desktop entry |
| `test/` | Load and locale tests |
| `test/end2end/` | Intent routing tests, golden and negative utterances, a TLE fixture |
| `docs/` | User documentation; start at `docs/index.md` |

## Setup and tests

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow ovos-core -e '.[test]'
.venv/bin/pytest test/                  # build-tests.yml, coverage.yml
.venv/bin/pytest test/end2end/          # ovoscope.yml
ruff check .                            # lint.yml
python3 docs/check_examples.py          # docs tables against the source
```

The workflow files are in `.github/workflows/`. All of them except `conventional-label.yml` call the shared workflows of `OpenVoiceOS/gh-automations`.

## Rules that the tests and workflows enforce

- Each locale has `where_iss` and `when_iss` intent files, each with a `.required` file that is not empty (`test/test_required_keywords.py`).
- Each sentence of those two intent files, and each golden sentence for them, holds one of the `.required` words.
- Each locale with intent files has a `golden_utterances_<tag>.jsonl` file (`test/end2end/test_golden_utterances.py`).
- Each language with a negative file also has a golden file.
- The end2end run fails when the routing rate is below `ovoscope_min_routing_rate` in `pyproject.toml`. A golden sentence that misses its intent, or a negative sentence that reaches an intent of this skill, lowers the rate and skips its test.
- The `en-US` locale must exist (`skill-check.yml`).
- `release_workflow.yml` writes `version.py` and `CHANGELOG.md`. Do not edit them by hand.

The end2end tests read the orbit data from `test/end2end/fixtures/` (`conftest.py`).

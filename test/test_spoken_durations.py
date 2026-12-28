from datetime import timedelta
from types import SimpleNamespace

import pytest

import ovos_skill_iss_location
from ovos_skill_iss_location import ISSLocationSkill
from ovos_utils.time import now_local

# The units are those of CLDR (units/long/duration-*), except in kab and the Swedish "dag". The numbers are those of the
# CLDR RBNF cardinals, except in eu, gl, kab and oc, which have none.
DAY_TWO_HOURS_FIVE_MINUTES = {
    "ca-ES": "un dia dues hores cinc minuts",
    "da-DK": "en dag to timer fem minutter",
    "de-DE": "ein Tag zwei Stunden fünf Minuten",
    "en-US": "one day two hours five minutes",
    "es-CO": "un día dos horas cinco minutos",
    "es-ES": "un día dos horas cinco minutos",
    "eu-ES": "egun bat bi ordu bost minutu",
    "fa-IR": "یک روز و دو ساعت و پنج دقیقه",
    "fr-FR": "un jour deux heures cinq minutes",
    "gl-ES": "un día dúas horas cinco minutos",
    "it-IT": "un giorno due ore cinque minuti",
    "kab": "yiwen n wass snat n sswayeɛ xemsa n ddqayeq",
    "nl-NL": "één dag twee uur vijf minuten",
    "oc-FR": "un jorn doas oras cinc minutas",
    "pl-PL": "jeden dzień dwie godziny pięć minut",
    "pt-BR": "um dia duas horas cinco minutos",
    "pt-PT": "um dia duas horas cinco minutos",
    "ru-RU": "один день два часа пять минут",
    "sv-SE": "en dag två timmar fem minuter",
}

# the last two words, in kab three: "xemsa n ddqayeq"
FIVE_MINUTES = {lang: " ".join(words.split()[-3 if lang == "kab" else -2:])
                for lang, words in DAY_TWO_HOURS_FIVE_MINUTES.items()}


@pytest.mark.parametrize("lang, words", DAY_TWO_HOURS_FIVE_MINUTES.items())
def test_the_wait_and_the_length_of_the_pass_are_spoken_in_words(monkeypatch, lang, words):
    now = now_local()
    monkeypatch.setattr(ovos_skill_iss_location, "now_local", lambda: now)
    monkeypatch.setattr(ovos_skill_iss_location, "SatellitePredictions", lambda *args, **kwargs: SimpleNamespace(
        predict=lambda: {"rise": {"time": now + timedelta(days=1, hours=2, minutes=5)}, "length": timedelta(minutes=5)}))
    spoken = []
    skill = SimpleNamespace(
        lang=lang, use_gui=False, location_pretty="Lisbon", location={"coordinate": {"latitude": 38.7, "longitude": -9.1}},
        gui=SimpleNamespace(release=lambda: None), speak_dialog=lambda name, data, wait: spoken.append((name, data)))
    ISSLocationSkill.handle_when(skill, None)
    assert spoken == [("location_when", {"duration": words, "toponym": "Lisbon"}),
                      ("visible_for", {"duration": FIVE_MINUTES[lang]})]

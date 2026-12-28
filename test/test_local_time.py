from datetime import datetime, timezone

from ovos_skill_iss_location import SatellitePredictions


def test_the_time_of_a_pass_is_utc():
    local = SatellitePredictions.to_local_time("2026-07-01T12:30:00Z")
    assert local.astimezone(timezone.utc) == datetime(2026, 7, 1, 12, 30, tzinfo=timezone.utc)

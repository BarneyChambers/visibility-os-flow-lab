from datetime import datetime, timezone

from flow_lab.greeting import timestamped_greeting


def test_timestamped_greeting_uses_fixed_clock():
    fixed_now = datetime(2026, 5, 26, 12, 30, 7, tzinfo=timezone.utc)

    assert timestamped_greeting("Visibility OS", clock=lambda: fixed_now) == (
        "Hello, Visibility OS! The current second is 07."
    )

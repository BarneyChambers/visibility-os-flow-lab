from collections.abc import Callable
from datetime import datetime, timezone

Clock = Callable[[], datetime]


def timestamped_greeting(name: str, *, clock: Clock | None = None) -> str:
    """Return a greeting annotated with the current UTC second.

    Tests can pass a fixed clock so the timestamp-sensitive assertion stays
    meaningful without depending on the wall clock.
    """
    now = clock() if clock is not None else datetime.now(timezone.utc)
    return f"Hello, {name}! The current second is {now.second:02d}."

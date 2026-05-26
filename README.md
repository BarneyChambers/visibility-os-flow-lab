# Visibility OS Flow Lab

A deliberately tiny repository for end-to-end testing of Visibility OS opportunity flows.

## What this repo tests

- Documentation fix issues
- Small bug fix issues
- Deflake test issues
- PR CI repair flows
- Fresh PR review flows
- WIP handoff flows

## Calculator API

```python
from flow_lab.calculator import add, multiply

add(2, 3)       # 5
multiply(2, 3)  # 6
```

## Config

`FLOW_LAB_MODE` is an optional environment variable used by local examples and
Visibility OS flow tests to label a run mode. Set it to `demo` when you want to
make it explicit that you are running the lab locally with sample inputs.

The calculator library does not read `FLOW_LAB_MODE` directly, so changing the
value does not alter `add` or `multiply` results. It is safe to leave unset for
normal test runs.

Usage example:

```bash
FLOW_LAB_MODE=demo PYTHONPATH=src python - <<'PY'
from flow_lab.calculator import add

print(add(2, 3))
PY
```

Expected output:

```text
5
```

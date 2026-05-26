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
add(-2, 3)      # 1
multiply(2, 3)  # 6
```

## Config

Set `FLOW_LAB_MODE=demo` when running examples locally.

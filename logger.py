"""Write small local diagnostic snapshots and gameplay events."""

import json
import time
from datetime import datetime
from pathlib import Path

_frame = 0
_start = time.monotonic()
_state_path = Path("game_state.jsonl")
_event_path = Path("game_events.jsonl")
_started = set()


def _write(path, record):
    mode = "a" if path in _started else "w"
    with path.open(mode, encoding="utf-8") as handle:
        handle.write(json.dumps(record) + "\n")
    _started.add(path)


def _metadata():
    return {
        "timestamp": datetime.now().strftime("%H:%M:%S.%f")[:-3],
        "elapsed_s": int(time.monotonic() - _start),
        "frame": _frame,
    }


def _sprite(sprite):
    values = {"type": type(sprite).__name__}
    for field, output in (("position", "pos"), ("velocity", "vel")):
        vector = getattr(sprite, field, None)
        if vector is not None:
            values[output] = [round(vector.x, 2), round(vector.y, 2)]
    for field, output in (("radius", "rad"), ("rotation", "rot")):
        value = getattr(sprite, field, None)
        if value is not None:
            values[output] = round(value, 2)
    return values


def log_state(screen, **groups):
    global _frame
    _frame += 1
    if _frame % 60 or _frame > 960:
        return
    state = _metadata()
    state["screen_size"] = list(screen.get_size())
    for name, group in groups.items():
        state[name] = {"count": len(group), "sprites": [_sprite(sprite) for sprite in list(group)[:10]]}
    _write(_state_path, state)


def log_event(name):
    _write(_event_path, {**_metadata(), "type": name})

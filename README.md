# Asteroids practice project

An AI-assisted practice implementation of the Boot.dev guided Asteroids project, using Python and Pygame. This is a learning exercise and demonstration, not a production game and not evidence of independent personal mastery.

## Run

Install Python 3.13 and [uv](https://docs.astral.sh/uv/), then run:

```sh
uv sync --locked
uv run main.py
```

Controls: A and D rotate; W and S move forward and backward; Space fires. Avoid incoming asteroids. Shooting larger asteroids produces two smaller, faster ones. The game ends when the ship collides with an asteroid. Close the window to exit.

The game has simple circular collision geometry and diagnostic JSONL logs. Logs are generated locally and excluded from Git. The current guided-project implementation does not include scoring, lives, object culling, or screen wrapping.

## Tests

Run the additional focused unit tests with `uv run python -m unittest discover -s tests -v`.

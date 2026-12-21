# pts-demo

A tiny greeting CLI. It exists to try out the `pr-test-scaffold` skill on a repository its author owns.

```
python -m pts_demo --name Ada     # Hello, Ada!
```

## Options

- `--name NAME`: who to greet (default `World`).
- `--greeting WORD`: the greeting word (default `Hello`); an empty value is rejected with exit code 2.
- `--repeat N`: print the greeting N times (default 1).

## Tests

```
python -m pytest
```

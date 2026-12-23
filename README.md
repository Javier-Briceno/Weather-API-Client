# Weather API Client

Small command-line client for WeatherAPI.com that also works offline with sample data.

## Offline example

```console
$ python weather_fetcher.py Berlin --mock mocks/sunny_berlin.json
Berlin: 22.4°C, 40% humidity, Sunny
```

## Limits

The sample is a fixed snapshot. Live queries require a WeatherAPI.com key
and an internet connection. The client reports current conditions only.

## How it works

The client reads a JSON file with `--mock` or requests current conditions
from WeatherAPI.com. It prints temperature, humidity and the weather
description. Add `--units imperial` for Fahrenheit or `--save` to overwrite
`cache.json` with the full response.

## Setup

Install uv and run `uv sync --locked` in the project directory.
Use `uv run python weather_fetcher.py Berlin --mock mocks/sunny_berlin.json`
to try the offline example.

For live data, set `WEATHER_KEY` to your own API key in your environment
or in a local `.env` file. Keep the key private. Then run:

```sh
uv run python weather_fetcher.py Berlin
```

## Tests

The tests use local samples and a simulated HTTP response. No key is required.

```sh
uv sync --locked
uv run --locked ruff check .
uv run --locked pytest
```

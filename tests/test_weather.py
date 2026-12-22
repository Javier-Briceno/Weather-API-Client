import pytest
import requests

from weather_fetcher import fetch_from_api, format_output, get_weather, load_mock_data


class TestMockDataLoading:
    def test_load_valid_mock_data(self):
        for sample in ("sunny_berlin", "fog_lima", "rain_tokyo", "snow_zurich", "thunderstorm_miami"):
            data = load_mock_data(f"mocks/{sample}.json")
            assert "location" in data
            assert "current" in data

    def test_load_invalid_mock_data(self):
        with pytest.raises(SystemExit):
            load_mock_data("mocks/non_existent_file.json")


class TestWeatherDataParsing:
    def test_get_weather_with_mock_data(self):
        weather = get_weather("Berlin", mock_path="mocks/sunny_berlin.json")
        assert weather["city"] == "Berlin"
        assert "temperature" in weather
        assert "humidity" in weather
        assert "condition" in weather
        assert weather["units"] == "metric"

    def test_units_metric(self):
        weather = get_weather("Berlin", units="metric", mock_path="mocks/sunny_berlin.json")
        assert weather["units"] == "metric"
        assert -50 <= weather["temperature"] <= 60

    def test_units_imperial(self):
        weather = get_weather("Berlin", units="imperial", mock_path="mocks/sunny_berlin.json")
        assert weather["units"] == "imperial"
        assert -60 <= weather["temperature"] <= 140


def test_invalid_api_json(monkeypatch):
    response = requests.Response()
    response.status_code = 200
    response._content = b"invalid"
    monkeypatch.setattr(requests, "get", lambda *args, **kwargs: response)
    with pytest.raises(SystemExit, match="Error parsing API response"):
        fetch_from_api("Berlin", "unused")


class TestOutputFormatting:
    def test_format_output_metric(self):
        weather = {
            "city": "Berlin",
            "temperature": 20.5,
            "humidity": 65,
            "condition": "Sunny",
            "units": "metric"
        }

        output = format_output(weather)
        assert "Berlin" in output
        assert "20.5°C" in output
        assert "65%" in output
        assert "Sunny" in output

    def test_format_output_imperial(self):
        weather = {
            "city": "New York",
            "temperature": 68.9,
            "humidity": 74,
            "condition": "Clear",
            "units": "imperial"
        }

        output = format_output(weather)
        assert "New York" in output
        assert "68.9°F" in output
        assert "74%" in output
        assert "Clear" in output

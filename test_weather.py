import pytest
import requests
from weather import get_weather

def test_get_weather(mocker):
    # Set up the mock to simulate the API response
    mock_response = mocker.Mock()
    mock_response.json.return_value = {"temperature": 25}
    mocker.patch('requests.get', return_value=mock_response)

    # Call the function and verify the result
    temperature = get_weather("Santiago")
    assert temperature == 25

    # Verify that the API was called with the correct parameters
    requests.get.assert_called_once_with("https://api.example.com/weather?city=Santiago")
import requests
import pytest
from unittest.mock import Mock, patch

URL = "http://localhost:8000/multiply"

def _make_response(status_code=200, json_data=None, json_exc=None, raise_for_status_exc=None):
    resp = Mock()
    resp.status_code = status_code
    if json_exc:
        resp.json = Mock(side_effect=json_exc)
    else:
        resp.json = Mock(return_value=json_data)
    if raise_for_status_exc:
        resp.raise_for_status = Mock(side_effect=raise_for_status_exc)
    else:
        resp.raise_for_status = Mock()
    return resp

def test_api_get_request_success():
    """Simulate a successful GET returning expected JSON including id and result."""
    mock_json = {"id": 1, "a": 3, "b": 4, "result": 12}
    with patch("requests.get", return_value=_make_response(200, json_data=mock_json)):
        response = requests.get(URL)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1
        assert data["result"] == 12

def test_api_get_request_missing_id():
    """Simulate a 200 response but JSON missing 'id' key."""
    mock_json = {"a": 3, "b": 4}
    with patch("requests.get", return_value=_make_response(200, json_data=mock_json)):
        response = requests.get(URL)
        assert response.status_code == 200
        data = response.json()
        assert "id" not in data

def test_api_get_request_404_raises_http_error():
    """Simulate a non-200 response and verify raise_for_status() raises HTTPError."""
    http_err = requests.exceptions.HTTPError("404 Not Found")
    mock_resp = _make_response(404, json_data={"detail": "Not found"}, raise_for_status_exc=http_err)
    with patch("requests.get", return_value=mock_resp):
        response = requests.get(URL)
        assert response.status_code == 404
        with pytest.raises(requests.exceptions.HTTPError):
            response.raise_for_status()

def test_api_get_request_timeout():
    """Simulate a network timeout when performing the GET request."""
    with patch("requests.get", side_effect=requests.exceptions.Timeout):
        with pytest.raises(requests.exceptions.Timeout):
            requests.get(URL)

def test_api_get_request_invalid_json():
    """Simulate a response whose .json() raises a ValueError (invalid JSON)."""
    mock_resp = _make_response(200, json_data=None, json_exc=ValueError("Invalid JSON"))
    with patch("requests.get", return_value=mock_resp):
        response = requests.get(URL)
        assert response.status_code == 200
        with pytest.raises(ValueError):
            _ = response.json()
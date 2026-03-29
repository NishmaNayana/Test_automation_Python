import pytest
import requests

import source.mock_service as service
import unittest.mock as mock

@mock.patch("source.mock_service.get_user")
def test_get_user_from_db(mock_get_user):
    mock_get_user.return_value = "Mocked Alice"
    user=service.get_user(1)
    assert user == "Mocked Alice"


@mock.patch("requests.get")
def test_get_user_json(mock_get):
    mock_response = mock.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"id":1,"name": "John Doe"}
    mock_get.return_value = mock_response
    data=service.get_users()
    assert data=={"id":1,"name": "John Doe"}

@mock.patch("requests.get")
def test_get_user_error(mock_get):
    mock_response = mock.Mock()
    mock_response.status_code = 400
    mock.return_value = mock_response
    with pytest.raises(requests.exceptions.HTTPError):
        service.get_users()

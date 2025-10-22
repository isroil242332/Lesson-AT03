import pytest
import requests
from unittest.mock import patch, Mock


def get_random_cat_image():
    """Упрощенная версия функции"""
    url = "https://api.thecatapi.com/v1/images/search"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        if data and isinstance(data, list) and len(data) > 0:
            return data[0].get('url')

    except requests.exceptions.RequestException:
        return None

    return None


# Тесты с pytest
class TestCatAPIWithPytest:

    @patch('requests.get')
    def test_successful_request(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{'url': 'https://example.com/cat.jpg'}]
        mock_get.return_value = mock_response

        result = get_random_cat_image()
        assert result == 'https://example.com/cat.jpg'

    @patch('requests.get')
    def test_404_error(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError()
        mock_get.return_value = mock_response

        result = get_random_cat_image()
        assert result is None

    @patch('requests.get')
    def test_connection_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.ConnectionError()

        result = get_random_cat_image()
        assert result is None

# Запуск тестов: pytest filename.py
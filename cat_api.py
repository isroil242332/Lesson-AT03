import requests
from typing import Optional, Dict, Any


def get_random_cat_image() -> Optional[str]:
    """
    Делает запрос к TheCatAPI для получения случайного изображения кошки.

    Returns:
        str: URL изображения кошки в случае успеха
        None: в случае ошибки запроса
    """
    url = "https://api.thecatapi.com/v1/images/search"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Вызывает исключение для статусов 4xx/5xx

        data = response.json()
        if data and isinstance(data, list) and len(data) > 0:
            return data[0].get('url')

    except requests.exceptions.RequestException:
        return None

    return None


# Тесты
import unittest
from unittest.mock import patch, Mock


class TestCatAPI(unittest.TestCase):

    @patch('requests.get')
    def test_successful_request_returns_correct_url(self, mock_get):
        """Тест успешного запроса и возврата правильного URL"""
        # Мокаем успешный ответ
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {
                'id': 'test_id',
                'url': 'https://cdn2.thecatapi.com/images/test.jpg',
                'width': 800,
                'height': 600
            }
        ]
        mock_get.return_value = mock_response

        result = get_random_cat_image()

        self.assertEqual(result, 'https://cdn2.thecatapi.com/images/test.jpg')
        mock_get.assert_called_once_with('https://api.thecatapi.com/v1/images/search')

    @patch('requests.get')
    def test_failed_request_returns_none(self, mock_get):
        """Тест неуспешного запроса (404) и возврата None"""
        # Мокаем ответ с ошибкой 404
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("404 Client Error")
        mock_get.return_value = mock_response

        result = get_random_cat_image()

        self.assertIsNone(result)

    @patch('requests.get')
    def test_network_error_returns_none(self, mock_get):
        """Тест сетевой ошибки и возврата None"""
        # Мокаем сетевую ошибку
        mock_get.side_effect = requests.exceptions.ConnectionError("Network error")

        result = get_random_cat_image()

        self.assertIsNone(result)

    @patch('requests.get')
    def test_empty_response_returns_none(self, mock_get):
        """Тест пустого ответа от API"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = []
        mock_get.return_value = mock_response

        result = get_random_cat_image()

        self.assertIsNone(result)


# Дополнительный пример использования функции
if __name__ == "__main__":
    # Запуск тестов
    unittest.main(argv=[''], exit=False)

    # Пример реального использования
    print("\n--- Пример реального запроса ---")
    cat_image_url = get_random_cat_image()
    if cat_image_url:
        print(f"URL случайного изображения кошки: {cat_image_url}")
    else:
        print("Не удалось получить изображение кошки")
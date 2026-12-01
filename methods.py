import time
import requests
from logger_conf import logger
import allure
import json
from pathlib import Path

class MakeURL:
    headers = {
        'User-Agent': 'MyGeocodingApp/1.0 (abramova-nemesh@gmail.com)',
        'Accept': 'application/json'
    }
    base_url = 'https://nominatim.openstreetmap.org/'
    timeout = 10

    def __init__(self, mode, params):
        self.mode=mode
        self.params=params

    def make_url(self):
        response = requests.get(url=MakeURL.base_url+self.mode, params=self.params, headers=MakeURL.headers, timeout=MakeURL.timeout)
        logger.info(f"URL запроса: {response.url}")
        return response

    @staticmethod
    def check_response_status_code(response):
        with allure.step("Получение статус кода запроса"):
            logger.info(f"Для URL запроса получен статус код: {response.status_code}")
            assert response.status_code == 200, f'Статус код отличается от 200 - {response.status_code}'

    @staticmethod
    def check_response_data(response):
        with allure.step("Получение тела ответа response_data"):
            response_data = response.json()
            logger.info(f"Получено тело ответа: {response_data}")
            return response_data

    def take_response_data(self):
        response = self.make_url()
        self.check_response_status_code(response)
        response_data = self.check_response_data(response)
        time.sleep(1)
        return response_data

def makes_url_reverse_geocode(lat, lon):
        logger.info(f"Координаты для обратного геокодинга lat={lat}, lon={lon}")
        coord = MakeURL(mode='reverse',
                        params={
                            'lat': lat,
                            'lon': lon,
                            'format': 'jsonv2',
                            'accept-language': 'ru'
                        })
        response_data = coord.take_response_data()
        return response_data


# функция для нахождения координат по адресу
def makes_url_search_geocode(street, city, county, country):
        logger.info(f"Поиск по адресу: {street}, {city}, {county}, {country}")
        address = MakeURL(mode='search',
                        params={
                            'street': street,
                            'city': city,
                            'county': county,
                            'country': country,
                            'format': 'jsonv2',
                            'accept-language': 'ru'
        })
        response_data = address.take_response_data()
        return response_data

# Получение координат из ответа
def get_coordinates(response_data):
    if len(response_data) != 0:
        actual_coord = {
            'lat': float(response_data[0]['lat']),
            'lon': float(response_data[0]['lon']),
        }
        logger.info(f"Получены координаты: {actual_coord}")
    else:
        actual_coord = None
        logger.info(f"По указанному адресу координаты не найдены")
    return actual_coord

#Чтение json файла
DATA_DIR = Path(__file__).parent

def load_json(filename: str):
    path =   DATA_DIR / filename
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)
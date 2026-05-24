from abc import ABC, abstractmethod
import requests

class BaseAPI(ABC):
    @abstractmethod
    def get_aeroplanes(self, country: str):
        pass


class AeroplanesAPI(BaseAPI):
    def __init__(self) -> None:
        self.openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
        self.opensky_url = 'https://opensky-network.org/api/states/all'

    def get_aeroplanes(self, country: str):
        headers = {'User-Agent': 'test-app/1.0'}
        params_geo = {'country': country, 'format': 'json', 'limit': 1}

        response = requests.get(self.openstreetmap_url, params=params_geo, headers=headers)
        data = response.json()

        if not data:
            raise ValueError(f"Страна {country} не найдена.")

        bbox = data[0].get('boundingbox')
        params_sky = {
            'lamin': bbox[0], 'lamax': bbox[1],
            'lomin': bbox[2], 'lomax': bbox[3]
        }

        response_sky = requests.get(self.opensky_url, params=params_sky)
        return response_sky.json().get('states', [])
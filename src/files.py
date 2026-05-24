import json
from abc import ABC, abstractmethod


class BaseSaver(ABC):
    @abstractmethod
    def add_aeroplane(self, aeroplane): pass

    @abstractmethod
    def get_by_criteria(self, **kwargs): pass

    @abstractmethod
    def delete_aeroplane(self, callsign): pass


class JSONSaver(BaseSaver):
    def __init__(self, filename="data.json"):
        self.filename = filename

    def add_aeroplane(self, aeroplane):
        data = self.get_all()
        data.append(aeroplane.to_dict())
        with open(self.filename, 'w') as f:
            json.dump(data, f)

    def get_by_criteria(self, **kwargs):  # Реализация фильтрации
        return [p for p in self.get_all() if p.get('country') == kwargs.get('country')]

    def delete_aeroplane(self, callsign):
        pass

    def get_all(self):
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except:
            return []
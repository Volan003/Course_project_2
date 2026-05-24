from src.airplane import Aeroplane
from src.api import AeroplanesAPI


def user_interaction():
    api = AeroplanesAPI()
    country = input("Введите название страны: ")
    raw_data = api.get_aeroplanes(country)

    aeroplanes = Aeroplane.cast_to_object_list(raw_data)

    # Фильтрация по стране
    country_planes = [p for p in aeroplanes if p.origin_country.lower() == country.lower()]

    top_n = int(input("Введите количество самолетов для топа: "))

    # Сортировка по высоте (используем магический метод __lt__)
    sorted_planes = sorted(country_planes, reverse=True)

    for plane in sorted_planes[:top_n]:
        print(f"Позывной: {plane.callsign}, Высота: {plane.baro_altitude}м")


if __name__ == "__main__":
    user_interaction()
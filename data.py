from datetime import datetime, timedelta


BASE_URL = "https://qa-scooter.praktikum-services.ru/"


def get_delivery_date(days):
    return (
        datetime.now() + timedelta(days=days)
    ).strftime("%d.%m.%Y")


ORDER_DATA_1 = {
    "name": "Иван",
    "surname": "Иванов",
    "address": "Москва, улица Ленина, 10",
    "metro": "Черкизовская",
    "phone": "89991234567",
    "date": get_delivery_date(2),
    "rent_period": "сутки",
    "color": "black",
    "comment": "Позвонить за час"
}


ORDER_DATA_2 = {
    "name": "Петр",
    "surname": "Петров",
    "address": "Москва, улица Пушкина, 15",
    "metro": "Сокольники",
    "phone": "89997654321",
    "date": get_delivery_date(3),
    "rent_period": "двое суток",
    "color": "grey",
    "comment": "Без звонка"
}
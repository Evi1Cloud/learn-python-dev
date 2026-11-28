categories = [
    {
        "id": 1,
        "name": "Стрижки и укладки",
        "services": [
            {"id": 1, "title": "Стрижка женская"},
            {"id": 2, "title": "Укладка феном"},
            {"id": 3, "title": "Кератиновое выпрямление"},
            {"id": 4, "title": "Стрижка мужская"},
            {"id": 5, "title": "Окрашивание тонирование"},
        ],
    },
    {
        "id": 2,
        "name": "Маникюр и педикюр",
        "services": [
            {"id": 6, "title": "Японский эстетический маникюр P.Shine"},
            {"id": 7, "title": "Комбинированный маникюр с покрытием гель-лак Luxio"},
            {"id": 8, "title": "Аппаратный премиум педикюр KART"},
            {"id": 9, "title": "Укрепление ногтей и IBX-терапия"},
            {"id": 10, "title": "Экспресс маникюр и педикюр в 4 руки"},
        ],
    },
    {
        "id": 3,
        "name": "Брови и ресницы",
        "services": [
            {"id": 11, "title": "Коррекция бровей воском"},
            {"id": 12, "title": "Окрашивание бровей хной"},
            {"id": 13, "title": "Ламинирование ресниц"},
            {"id": 14, "title": "Ботокс для ресниц"},
        ],
    },
    {
        "id": 4,
        "name": "Спа-процедуры",
        "services": [
            {"id": 15, "title": 'SPA-программа "Релакс"'},
            {"id": 16, "title": "Обертывание шоколадное"},
            {"id": 17, "title": "Пилинг тела с солями Мёртвого моря"},
            {"id": 18, "title": "Массаж спины классический"},
        ],
    },
]


def category_to_response(category: dict) -> dict:
    return {
        "id": category["id"],
        "name": category["name"],
        "servicesCount": len(category["services"]),
    }


def get_categories() -> list[dict]:
    return [category_to_response(category) for category in categories]


def get_category(category_id: int) -> dict | None:
    for category in categories:
        if category["id"] == category_id:
            return category_to_response(category)
    return None

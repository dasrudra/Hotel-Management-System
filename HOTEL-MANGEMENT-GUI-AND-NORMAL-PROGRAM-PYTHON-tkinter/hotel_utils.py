ROOM_RANGES = {
    "Deluxe": range(101, 111),
    "Premium": range(201, 211),
    "Suite": range(301, 306)
}

PRICE_PER_DAY = {
    "Deluxe": 2000,
    "Premium": 3000,
    "Suite": 5000
}

import hotel_db


def available_room(category):
    """
    Returns first available room in selected category.
    Raises error if none available.
    """
    occupied_rooms = hotel_db.get_occupied_rooms()

    for room in ROOM_RANGES[category]:
        if room not in occupied_rooms:
            return room

    raise Exception(f"No {category} rooms available!")


def calculate_price(category, days):
    """
    Calculates total dynamically.
    """
    return PRICE_PER_DAY[category] * days
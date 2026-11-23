def display_user_id(user_id: int | str) -> None:
    print("User ID:", user_id)


def calculate_price(price: int | float) -> float:
    return float(price)


# Accept an integer ID
display_user_id(101)

# Accept a string ID
display_user_id("USR-2026")

# Accept integer or decimal prices
print("Price:", calculate_price(500))
print("Price:", calculate_price(250.75))

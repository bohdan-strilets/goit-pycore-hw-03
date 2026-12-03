import random

MIN_NUMBER = 1
MAX_NUMBER = 1000


def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list[int]:
    available_numbers = range(min_num, max_num + 1)

    validation_rules = [
        min_num < MIN_NUMBER,
        max_num > MAX_NUMBER,
        max_num < min_num,
        quantity < MIN_NUMBER,
        quantity > len(available_numbers),
    ]

    if any(validation_rules):
        return []

    numbers = random.sample(available_numbers, quantity)
    return sorted(numbers)


# Good
print(get_ticket_numbers(1, 49, 6))
print(get_ticket_numbers(5, 5, 1))
print(len(get_ticket_numbers(1, 1000, 1000)))
print(get_ticket_numbers(1, 1000, 1))
# Bad
print(get_ticket_numbers(0, 49, 6))
print(get_ticket_numbers(-5, 49, 6))
print(get_ticket_numbers(1, 1001, 6))
print(get_ticket_numbers(50, 10, 3))
print(get_ticket_numbers(1, 49, 0))
print(get_ticket_numbers(1, 49, -3))
print(get_ticket_numbers(10, 15, 7))
print(get_ticket_numbers(1, 5, 10))

import re


def normalize_phone(phone_number: str) -> str:
    # cleaning
    cleanup_pattern = r"[^0-9+]"
    # normalized to +380
    normalization_pattern = r"^(?:\+380|380|80|0)"
    # validation
    valid_pattern = r"\+380\d{9}"

    cleaned_phone = re.sub(cleanup_pattern, "", phone_number)
    normalized_phone = re.sub(normalization_pattern, "+380", cleaned_phone)

    if not re.fullmatch(valid_pattern, normalized_phone):
        return ""

    return normalized_phone


raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
    "",
    "abc",
    "123",
    "+380",
    "+38050123456789999",
    "050+123-45-67",
    "++380501234567",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)

from src.masks import get_mask_card_number, get_mask_account
from datetime import datetime


def mask_account_card(card_info: str) -> str:
    """
    Маскирует номер карты или счёта, сохраняя название.
    Пример: "Visa Platinum 7000792289606361" -> "Visa Platinum 7000 79** **** 6361"
    """
    if not card_info:
        return ""

    # Отделяем название (все нецифровые символы в начале) от номера (цифры в конце)
    name = "".join(ch for ch in card_info if not ch.isdigit()).strip()
    number = "".join(ch for ch in card_info if ch.isdigit())

    # Выбираем тип маскировки по длине номера:
    # счёт — 20 цифр, карта — 16 (или меньше)
    if len(number) == 20:
        masked = get_mask_account(number)
    else:
        masked = get_mask_card_number(number)

    return f"{name} {masked}".strip()


def get_date(date_str: str) -> str:
    dt = datetime.fromisoformat(date_str)
    return dt.strftime("%d.%m.%Y")


print(mask_account_card("MasterCard 7158300734726758"))
print(get_date("2024-03-11T02:26:18.671407"))
# изменения
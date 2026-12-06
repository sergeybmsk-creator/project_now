def get_mask_card_number(card_number: str) -> str:
    """
    Маскирует номер банковской карты.

    Аргументы:
        card_number: Номер карты (строка из 16 цифр)

    Возвращает:
        Замаскированный номер в формате "XXXX XX** **** XXXX"
    """
    card_number = card_number.replace(" ", "")
    masked = card_number[:6] + "******" + card_number[-4:]

    blocks = []
    for i in range(0, len(masked), 4):  # Универсально для любой длины
        blocks.append(masked[i : i + 4])

    return " ".join(blocks)


def get_mask_account(account_number: str) -> str:
    """
    Маскирует номер банковского счета.

    Аргументы:
        account_number: Номер счета (строка)

    Возвращает:
        Замаскированный номер в формате "**XXXX"
    """
    account_number = account_number.replace(" ", "")
    return "**" + account_number[-4:]


print(get_mask_card_number("1234567891011122"))
print(get_mask_account("1234567891011122"))

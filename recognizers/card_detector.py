
import re


def luhn_check(card_number):
    digits = [int(digit) for digit in card_number]
    total = 0

    for index, digit in enumerate(reversed(digits)):
        if index % 2 == 1:
            digit *= 2

            if digit > 9:
                digit -= 9

        total += digit

    return total % 10 == 0


def detect_card(text):
    card_pattern = r'(?<!\d)\d(?:[ -]?\d){12,18}(?!\d)'
    candidates = re.finditer(card_pattern, text, re.IGNORECASE)

    context_pattern = re.compile(
        r'credit card|debit card|card number|payment card|'
        r'card details|card no|customer card|billing card|'
        r'saved card|registered card|visa|mastercard',
        re.IGNORECASE
    )

    valid_cards = []

    for match in candidates:
        candidate = match.group()
        card_number = re.sub(r'[ -]', '', candidate)

        if not 13 <= len(card_number) <= 19:
            continue

        if not luhn_check(card_number):
            continue

        start = max(0, match.start() - 50)
        end = min(len(text), match.end() + 50)
        context = text[start:end]

        if context_pattern.search(context):
            valid_cards.append(candidate)

    return valid_cards

import regex as re

def price_formatter(price) -> int:
    price = str(price)
    numbers = re.findall(r'[0-9\.]', price)
    clean_price = ''.join(numbers)

    if clean_price == '' or clean_price is None:
        return 0

    clean_price = clean_price.replace(',', '')
    if clean_price.count('.') > 1:
        clean_price = clean_price.rsplit('.', 1)[0] + clean_price.rsplit('.', 1)[1].replace('.', '')

    clean_price = float(clean_price) * 1_000_000
    return int(clean_price) if clean_price != 0 else None

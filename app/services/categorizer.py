def categorize_price(price: int) -> int:
    if price <= 125_000_000:
        return 1
    elif price <= 200_000_000:
        return 2
    elif price <= 400_000_000:
        return 3
    elif price <= 800_000_000:
        return 4
    else:
        return 5
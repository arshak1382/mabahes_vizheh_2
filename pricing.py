NEIGHBORHOOD_PRICES: dict[str, float] = {
    "پاسداران": 150_000_000,
    "نارمک": 80_000_000,
    "صادقیه": 100_000_000,
    "تهرانپارس": 70_000_000,
    "شهرک غرب": 180_000_000,
    "ولنجک": 220_000_000,
    "افسریه": 45_000_000,
    "یوسف‌آباد": 120_000_000,
}


def get_base_price(neighborhood: str) -> float | None:
    """جستجوی محله با تطبیق دقیق یا جزئی."""
    if neighborhood in NEIGHBORHOOD_PRICES:
        return NEIGHBORHOOD_PRICES[neighborhood]
    for name, price in NEIGHBORHOOD_PRICES.items():
        if neighborhood in name or name in neighborhood:
            return price
    return None


def estimate_price(
    area: float,
    bedrooms: int,
    base_price_per_meter: float,
    year_built: int | None = None,
    floor: int | None = None,
) -> tuple[float, float]:
    """
    محاسبه قیمت مرجع با چند ضریب ساده.
    خروجی: (قیمت هر متر مربع نهایی، قیمت کل)
    """
    price_per_meter = base_price_per_meter

    # ضریب تعداد اتاق خواب (نسبت به میانگین ~2 اتاق)
    if bedrooms >= 4:
        price_per_meter *= 1.05
    elif bedrooms == 3:
        price_per_meter *= 1.02
    elif bedrooms <= 1:
        price_per_meter *= 0.97

    # ضریب سال ساخت (ساختمان قدیمی‌تر ارزان‌تر)
    if year_built is not None:
        age = 1403 - year_built
        if age <= 5:
            price_per_meter *= 1.15
        elif age <= 15:
            price_per_meter *= 1.05
        elif age >= 30:
            price_per_meter *= 0.85

    # ضریب طبقه
    if floor is not None:
        if floor <= 0:  # زیرزمین/همکف
            price_per_meter *= 0.95
        elif floor >= 5:
            price_per_meter *= 1.03

    total = price_per_meter * area
    return round(price_per_meter), round(total)
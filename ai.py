import httpx
from config import settings

SYSTEM_PROMPT = """تو یک دستیار قیمت‌گذاری املاک در ایران هستی.
وظیفه‌ات این است که بر اساس داده‌های مرجع زیر، یک توضیح کوتاه و طبیعی (حداکثر ۳ جمله) درباره تخمین قیمت بنویسی.

قواعد:
- فقط بر اساس اعداد ارائه‌شده توضیح بده، عدد جدیدی از خودت نساز.
- لحن حرفه‌ای و محتاطانه باشد.
- حتماً ذکر کن که این یک «تخمین مرجع» است.
- به فارسی روان پاسخ بده.
"""


async def generate_explanation(
    neighborhood: str,
    area: float,
    bedrooms: int,
    price_per_meter: float,
    total_price: float,
) -> str:
    """فراخوانی مدل سازگار با OpenAI برای تولید توضیح."""
    user_prompt = (
        f"محله: {neighborhood}\n"
        f"متراژ: {area} متر مربع\n"
        f"تعداد اتاق خواب: {bedrooms}\n"
        f"قیمت مرجع هر متر مربع: {price_per_meter:,.0f} تومان\n"
        f"قیمت کل تخمینی: {total_price:,.0f} تومان\n\n"
        "لطفاً یک توضیح کوتاه درباره این تخمین بنویس."
    )

    payload = {
        "model": settings.ai_model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.3,
        "max_tokens": 300,
    }

    headers = {
        "Authorization": f"Bearer {settings.ai_api_key}",
        "Content-Type": "application/json",
    }

    async with httpx.AsyncClient(timeout=settings.request_timeout) as client:
        resp = await client.post(
            f"{settings.ai_base_url.rstrip('/')}/chat/completions",
            json=payload,
            headers=headers,
        )
        resp.raise_for_status()
        data = resp.json()

    return data["choices"][0]["message"]["content"].strip()
from pydantic import BaseModel, Field


class PriceRequest(BaseModel):
    area: float = Field(..., gt=0, description="متراژ (متر مربع)")
    bedrooms: int = Field(..., ge=0, le=20, description="تعداد اتاق خواب")
    neighborhood: str = Field(..., min_length=2, description="نام محله")
    year_built: int | None = Field(None, ge=1300, le=1420, description="سال ساخت (اختیاری)")
    floor: int | None = Field(None, ge=-5, le=100, description="طبقه (اختیاری)")


class PriceResponse(BaseModel):
    neighborhood: str
    area: float
    bedrooms: int
    price_per_meter: float
    estimated_price: float
    currency: str = "تومان"
    explanation: str
    disclaimer: str = "این تخمین صرفاً مرجع است و قیمت واقعی معامله باید با داده‌های بازار تأیید شود."
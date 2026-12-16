from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from ai import generate_explanation
from pricing import estimate_price, get_base_price
from schemas import PriceRequest, PriceResponse

app = FastAPI(
    title="دستیار قیمت‌گذاری املاک",
    description="API تخمین قیمت ملک بر اساس متراژ، تعداد اتاق خواب و محله",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/estimate", response_model=PriceResponse)
async def estimate(req: PriceRequest):
    base = get_base_price(req.neighborhood)
    if base is None:
        raise HTTPException(
            status_code=404,
            detail=f"محله «{req.neighborhood}» در داده‌های مرجع یافت نشد.",
        )

    price_per_meter, total = estimate_price(
        area=req.area,
        bedrooms=req.bedrooms,
        base_price_per_meter=base,
        year_built=req.year_built,
        floor=req.floor,
    )

    try:
        explanation = await generate_explanation(
            neighborhood=req.neighborhood,
            area=req.area,
            bedrooms=req.bedrooms,
            price_per_meter=price_per_meter,
            total_price=total,
        )
    except Exception as e:
        # اگر مدل هوش مصنوعی در دسترس نبود، API از کار نیفتد
        explanation = (
            f"بر اساس قیمت مرجع محله {req.neighborhood}، ملک {req.area} متری "
            f"با {req.bedrooms} اتاق خواب حدود {total:,.0f} تومان ارزش دارد. "
            "این یک تخمین مرجع است."
        )

    return PriceResponse(
        neighborhood=req.neighborhood,
        area=req.area,
        bedrooms=req.bedrooms,
        price_per_meter=price_per_meter,
        estimated_price=total,
        explanation=explanation,
    )
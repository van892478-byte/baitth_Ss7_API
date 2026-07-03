from fastapi import FastAPI, status, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

promo_codes_db = {
    "SUMMER25": {"code": "SUMMER25", "discount_rate": 0.15, "max_budget": 50000000, "is_active": True},
    "WELCOME50": {"code": "WELCOME50", "discount_rate": 0.50, "max_budget": 10000000, "is_active": False}
}

class PromoPublic(BaseModel):
    code: str
    discount_rate: float

@app.exception_handler(HTTPException)
async def error_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "data": None,
            "error": "Lỗi xử lý",
            "message": exc.detail,
            "timestamp": str(datetime.now()), 
            "path": request.url.path
        }
    )

@app.get("/promos/{code}", response_model=PromoPublic)
def get_promo(code: str):
    if code not in promo_codes_db:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Mã giảm giá không tồn tại")
        
    if promo_codes_db[code]["is_active"] == False:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Mã giảm giá đã hết hạn sử dụng")
        
    return promo_codes_db[code]
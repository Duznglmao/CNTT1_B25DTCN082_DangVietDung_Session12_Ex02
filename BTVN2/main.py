"""
Lỗi gặp phải: thiếu db.commit() và không đóng session

Cách sửa:
Thêm hàm get_db() để quản lý session
Thêm db.commit() để lưu thay đổi vào database
Thêm db.refresh() để lấy dữ liệu mới nhất sau khi update
Sử dụng HTTPException để trả về lỗi chuẩn
"""

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db, engine
from models import Base
from schemas import CustomerUpdate, CustomerResponse
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.put("/customers/{customer_id}")
def update_customer(
    customer_id: int, customer_update: CustomerUpdate, db: Session = Depends(get_db)
):
    customer = crud.get_customer_by_id(db, customer_id)

    if customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )

    updated_customer = crud.update_customer(db, customer, customer_update)

    return {
        "message": "Customer updated successfully",
        "data": CustomerResponse.model_validate(updated_customer),
    }

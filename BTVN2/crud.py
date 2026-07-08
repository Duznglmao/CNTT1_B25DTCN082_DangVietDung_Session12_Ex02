from sqlalchemy.orm import Session

from models import CustomerModel
from schemas import CustomerUpdate


def get_customer_by_id(db: Session, customer_id: int):
    return db.query(CustomerModel).filter(CustomerModel.id == customer_id).first()


def update_customer(
    db: Session, customer: CustomerModel, customer_update: CustomerUpdate
):
    customer.full_name = customer_update.full_name
    customer.phone = customer_update.phone
    customer.address = customer_update.address

    db.commit()
    db.refresh(customer)

    return customer

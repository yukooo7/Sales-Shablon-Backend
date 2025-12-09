from sqlalchemy.orm import Session
from app.repository.order_Item.create_order_item_repo import create_order_item_r
from app.repository.product.get_product_by_id import get_product_by_id_repo
from app.repository.order.get_order_by_id import get_order_by_id_repo
from app.schemas.orderitem import OrderItemCreate
from app.models.orderitem import OrderItem
from app.schemas.exceptons import NotFoundError

def create_order_item_serv(db: Session, data: OrderItemCreate):
    product = get_product_by_id_repo(db, data.product_id)
    if product is None:
        raise NotFoundError("Product not found")
    
    order = get_order_by_id_repo(db, data.order_id)
    if order is None:
        raise NotFoundError("order not found")

    new_data = OrderItem(**data.dict())
    created_order_item = create_order_item_r(db, new_data)
    return created_order_item
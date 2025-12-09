from fastapi import APIRouter

from app.handler.customer.register import router as register
from app.handler.customer.get_user_by_email import router as get_user_by_email_route
from app.handler.customer.get_user_by_id import router as get_user_by_id_route
from app.handler.customer.update_user import router as update_user_route
from app.handler.customer.delete_user import router as delete_user_route

from app.handler.product.create_product import router as create_product_route
from app.handler.product.get_all_product import router as get_all_product_route
from app.handler.product.get_product_by_id import router as get_product_by_id_route
from app.handler.product.update_ptoduct import router as update_product_route
from app.handler.product.delete_product import router as delete_product_route

from app.handler.order.create_order import router as create_order_route
from app.handler.order.get_all_orders import router as get_all_orders_route
from app.handler.order.get_order_by_id import router as get_order_by_id_route
from app.handler.order.delete_order import router as delete_order_route

from app.handler.orderItem.create_order_item import router as create_order_item_route
from app.handler.orderItem.get_all_order_item_by_order_id import router as get_all_order_item_route
from app.handler.orderItem.get_order_item import router as get_order_item_by_id_route
from app.handler.orderItem.update_order_item import router as update_order_item_route
from app.handler.orderItem.delete_order_item import router as delete_order_item_by_id_route
from app.handler.orderItem.delete_order_item_by_order_id import router as delete_order_items_by_order_id_route

api_router = APIRouter()

api_router.include_router(register, prefix="/user")
api_router.include_router(get_user_by_email_route, prefix="/user")
api_router.include_router(get_user_by_id_route, prefix="/user")
api_router.include_router(update_user_route, prefix="/user")
api_router.include_router(delete_user_route, prefix="/user")

api_router.include_router(create_product_route, prefix="/product")
api_router.include_router(get_all_product_route, prefix="/product")
api_router.include_router(get_product_by_id_route, prefix="/product")
api_router.include_router(update_product_route, prefix="/product")
api_router.include_router(delete_product_route, prefix="/product")

api_router.include_router(create_order_route, prefix="/order")
api_router.include_router(get_all_orders_route, prefix="/order")
api_router.include_router(get_order_by_id_route, prefix="/order")
api_router.include_router(delete_order_route, prefix="/order")

api_router.include_router(create_order_item_route, prefix="/order_item")
api_router.include_router(get_all_order_item_route, prefix="/order_item")
api_router.include_router(get_order_item_by_id_route, prefix="/order_item")
api_router.include_router(get_all_order_item_route, prefix="/order_item")
api_router.include_router(update_order_item_route, prefix="/order_item")
api_router.include_router(delete_order_item_by_id_route, prefix="/order_item")
api_router.include_router(delete_order_items_by_order_id_route, prefix="/order_item")

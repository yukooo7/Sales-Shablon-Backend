from enum import Enum

class OrderStatus(str, Enum):
    NEW = "new"
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class OrderItemBase(BaseModel):
    """Базовая схема товара в заказе"""
    product_name: str = Field(..., min_length=1, max_length=100, description="Название товара")
    quantity: int = Field(..., gt=0, description="Количество (больше нуля)")


class OrderItemCreate(OrderItemBase):
    """Схема для создания товара (при создании заказа)"""
    pass


class OrderItemResponse(OrderItemBase):
    """Схема товара в ответе API"""
    id: int
    order_id: int

    class Config:
        from_attributes = True  # позволяет создавать модель из ORM-объекта


class OrderCreate(BaseModel):
    """Схема для создания заказа"""
    user_id: int = Field(..., gt=0, description="ID пользователя")
    items: list[OrderItemCreate] = Field(..., min_length=1, description="Список товаров (мин. 1 позиция)")


class OrderResponse(BaseModel):
    """Схема заказа в ответе API"""
    id: int
    user_id: int
    status: str
    created_at: datetime
    items: list[OrderItemResponse]

    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    """Стандартная схема ошибки"""
    detail: str
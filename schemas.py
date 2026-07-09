from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Categories(BaseModel):
    name: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    name: str
    description: Optional[str]=None
    price: float
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    name: str
    description: Optional[str]=None
    price: float
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ShopOrderItems(BaseModel):
    shop_order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None


class ReadShopOrderItems(BaseModel):
    shop_order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ShopOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: float
    status: Optional[str]=None
    payment_provider: Optional[str]=None
    payment_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadShopOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: float
    status: Optional[str]=None
    payment_provider: Optional[str]=None
    payment_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostShopOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Any = Field(...)
    status: Optional[str]=None
    payment_provider: Optional[str]=None
    payment_id: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutShopOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    total_amount: Any = Field(...)
    status: Optional[str]=None
    payment_provider: Optional[str]=None
    payment_id: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostShopOrderItems(BaseModel):
    shop_order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutShopOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    shop_order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShopOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_shop_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShopOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_shop_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShopOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_shop_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShopOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_shop_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

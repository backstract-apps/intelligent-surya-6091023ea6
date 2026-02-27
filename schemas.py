from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    monthly_budget_limit: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    monthly_budget_limit: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    merchant_name: Optional[str]=None
    receipt_image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadExpenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    merchant_name: Optional[str]=None
    receipt_image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    merchant_name: Optional[str]=None
    receipt_image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    merchant_name: Optional[str]=None
    receipt_image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    monthly_budget_limit: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    monthly_budget_limit: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

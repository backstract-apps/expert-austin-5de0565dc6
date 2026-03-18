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
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Incomes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    source: Optional[str]=None
    entry_date_dt: Optional[Any]=None


class ReadIncomes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    source: Optional[str]=None
    entry_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    category: Optional[str]=None
    entry_date_dt: Optional[Any]=None


class ReadExpenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    category: Optional[str]=None
    entry_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Budgets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    monthly_limit: Optional[float]=None
    month_year: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBudgets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    monthly_limit: Optional[float]=None
    month_year: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostBudgets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    monthly_limit: Optional[Any]=None
    month_year: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBudgetsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    monthly_limit: Optional[Any]=None
    month_year: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIncomes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    source: Optional[str]=None
    entry_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIncomesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    source: Optional[str]=None
    entry_date_dt: Optional[str]=None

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



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    category: Optional[str]=None
    entry_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    category: Optional[str]=None
    entry_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for get_budgets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_budgets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIncomesIdQueryParams(BaseModel):
    """Query parameter validation for get_incomes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIncomesIdQueryParams(BaseModel):
    """Query parameter validation for delete_incomes_id"""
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


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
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

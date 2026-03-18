from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_budgets(request: Request, db: Session):

    query = db.query(models.Budgets)

    budgets_all = query.all()
    budgets_all = (
        [new_data.to_dict() for new_data in budgets_all] if budgets_all else budgets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_all": budgets_all},
    }
    return res


async def get_budgets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))

    budgets_one = query.first()

    budgets_one = (
        (
            budgets_one.to_dict()
            if hasattr(budgets_one, "to_dict")
            else vars(budgets_one)
        )
        if budgets_one
        else budgets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_one": budgets_one},
    }
    return res


async def post_budgets(
    request: Request,
    db: Session,
    raw_data: schemas.PostBudgets,
):
    user_id: Union[int, float] = raw_data.user_id
    monthly_limit: float = raw_data.monthly_limit
    month_year: str = raw_data.month_year
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "month_year": month_year,
        "created_at_dt": created_at_dt,
        "monthly_limit": monthly_limit,
    }
    new_budgets = models.Budgets(**record_to_be_added)
    db.add(new_budgets)
    db.commit()
    # db.refresh(new_budgets)
    budgets_inserted_record = new_budgets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_inserted_record": budgets_inserted_record},
    }
    return res


async def put_budgets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBudgetsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    monthly_limit: float = raw_data.monthly_limit
    month_year: str = raw_data.month_year
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))
    budgets_edited_record = query.first()

    if budgets_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "month_year": month_year,
            "created_at_dt": created_at_dt,
            "monthly_limit": monthly_limit,
        }.items():
            setattr(budgets_edited_record, key, value)

        db.commit()

        # db.refresh(budgets_edited_record)

        budgets_edited_record = (
            budgets_edited_record.to_dict()
            if hasattr(budgets_edited_record, "to_dict")
            else vars(budgets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_edited_record": budgets_edited_record},
    }
    return res


async def delete_budgets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        budgets_deleted = record_to_delete.to_dict()
    else:
        budgets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_deleted": budgets_deleted},
    }
    return res


async def get_incomes(request: Request, db: Session):

    query = db.query(models.Incomes)

    incomes_all = query.all()
    incomes_all = (
        [new_data.to_dict() for new_data in incomes_all] if incomes_all else incomes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incomes_all": incomes_all},
    }
    return res


async def get_incomes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Incomes)
    query = query.filter(and_(models.Incomes.id == id))

    incomes_one = query.first()

    incomes_one = (
        (
            incomes_one.to_dict()
            if hasattr(incomes_one, "to_dict")
            else vars(incomes_one)
        )
        if incomes_one
        else incomes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incomes_one": incomes_one},
    }
    return res


async def post_incomes(
    request: Request,
    db: Session,
    raw_data: schemas.PostIncomes,
):
    user_id: Union[int, float] = raw_data.user_id
    amount: float = raw_data.amount
    source: str = raw_data.source
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)

    record_to_be_added = {
        "amount": amount,
        "source": source,
        "user_id": user_id,
        "entry_date_dt": entry_date_dt,
    }
    new_incomes = models.Incomes(**record_to_be_added)
    db.add(new_incomes)
    db.commit()
    # db.refresh(new_incomes)
    incomes_inserted_record = new_incomes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incomes_inserted_record": incomes_inserted_record},
    }
    return res


async def put_incomes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutIncomesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    amount: float = raw_data.amount
    source: str = raw_data.source
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)

    query = db.query(models.Incomes)
    query = query.filter(and_(models.Incomes.id == id))
    incomes_edited_record = query.first()

    if incomes_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "source": source,
            "user_id": user_id,
            "entry_date_dt": entry_date_dt,
        }.items():
            setattr(incomes_edited_record, key, value)

        db.commit()

        # db.refresh(incomes_edited_record)

        incomes_edited_record = (
            incomes_edited_record.to_dict()
            if hasattr(incomes_edited_record, "to_dict")
            else vars(incomes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incomes_edited_record": incomes_edited_record},
    }
    return res


async def delete_incomes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Incomes)
    query = query.filter(and_(models.Incomes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        incomes_deleted = record_to_delete.to_dict()
    else:
        incomes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incomes_deleted": incomes_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_expenses(request: Request, db: Session):

    query = db.query(models.Expenses)

    expenses_all = query.all()
    expenses_all = (
        [new_data.to_dict() for new_data in expenses_all]
        if expenses_all
        else expenses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_all": expenses_all},
    }
    return res


async def get_expenses_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    expenses_one = query.first()

    expenses_one = (
        (
            expenses_one.to_dict()
            if hasattr(expenses_one, "to_dict")
            else vars(expenses_one)
        )
        if expenses_one
        else expenses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_one": expenses_one},
    }
    return res


async def post_expenses(
    request: Request,
    db: Session,
    raw_data: schemas.PostExpenses,
):
    user_id: Union[int, float] = raw_data.user_id
    amount: float = raw_data.amount
    category: str = raw_data.category
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)

    record_to_be_added = {
        "amount": amount,
        "user_id": user_id,
        "category": category,
        "entry_date_dt": entry_date_dt,
    }
    new_expenses = models.Expenses(**record_to_be_added)
    db.add(new_expenses)
    db.commit()
    # db.refresh(new_expenses)
    expenses_inserted_record = new_expenses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_inserted_record": expenses_inserted_record},
    }
    return res


async def put_expenses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutExpensesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    amount: float = raw_data.amount
    category: str = raw_data.category
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))
    expenses_edited_record = query.first()

    if expenses_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "user_id": user_id,
            "category": category,
            "entry_date_dt": entry_date_dt,
        }.items():
            setattr(expenses_edited_record, key, value)

        db.commit()

        # db.refresh(expenses_edited_record)

        expenses_edited_record = (
            expenses_edited_record.to_dict()
            if hasattr(expenses_edited_record, "to_dict")
            else vars(expenses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_edited_record": expenses_edited_record},
    }
    return res


async def delete_expenses_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        expenses_deleted = record_to_delete.to_dict()
    else:
        expenses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_deleted": expenses_deleted},
    }
    return res

from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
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
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_user_restrictions(db: Session):

    query = db.query(models.UserRestrictions)

    user_restrictions_all = query.all()
    user_restrictions_all = (
        [new_data.to_dict() for new_data in user_restrictions_all]
        if user_restrictions_all
        else user_restrictions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_all": user_restrictions_all},
    }
    return res


async def get_user_restrictions_user_id(db: Session, user_id: int):

    query = db.query(models.UserRestrictions)
    query = query.filter(and_(models.UserRestrictions.user_id == user_id))

    user_restrictions_one = query.first()

    user_restrictions_one = (
        (
            user_restrictions_one.to_dict()
            if hasattr(user_restrictions_one, "to_dict")
            else vars(user_restrictions_one)
        )
        if user_restrictions_one
        else user_restrictions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_one": user_restrictions_one},
    }
    return res


async def get_dietary_restrictions(db: Session):

    query = db.query(models.DietaryRestrictions)

    dietary_restrictions_all = query.all()
    dietary_restrictions_all = (
        [new_data.to_dict() for new_data in dietary_restrictions_all]
        if dietary_restrictions_all
        else dietary_restrictions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dietary_restrictions_all": dietary_restrictions_all},
    }
    return res


async def post_dietary_restrictions(
    db: Session, raw_data: schemas.PostDietaryRestrictions
):
    name: str = raw_data.name
    type: str = raw_data.type
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"name": name, "type": type, "created_at": created_at}
    new_dietary_restrictions = models.DietaryRestrictions(**record_to_be_added)
    db.add(new_dietary_restrictions)
    db.commit()
    db.refresh(new_dietary_restrictions)
    dietary_restrictions_inserted_record = new_dietary_restrictions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "dietary_restrictions_inserted_record": dietary_restrictions_inserted_record
        },
    }
    return res


async def get_food_items(db: Session):

    query = db.query(models.FoodItems)

    food_items_all = query.all()
    food_items_all = (
        [new_data.to_dict() for new_data in food_items_all]
        if food_items_all
        else food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_all": food_items_all},
    }
    return res


async def post_food_items(db: Session, raw_data: schemas.PostFoodItems):
    name: str = raw_data.name
    brand: str = raw_data.brand
    barcode: str = raw_data.barcode
    source: str = raw_data.source
    serving_size_g: float = raw_data.serving_size_g
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g

    record_to_be_added = {
        "name": name,
        "brand": brand,
        "source": source,
        "barcode": barcode,
        "calories": calories,
        "protein_g": protein_g,
        "serving_size_g": serving_size_g,
    }
    new_food_items = models.FoodItems(**record_to_be_added)
    db.add(new_food_items)
    db.commit()
    db.refresh(new_food_items)
    food_items_inserted_record = new_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_inserted_record": food_items_inserted_record},
    }
    return res


async def put_food_items_id(db: Session, raw_data: schemas.PutFoodItemsId):
    id: int = raw_data.id
    name: str = raw_data.name
    brand: str = raw_data.brand
    barcode: str = raw_data.barcode
    source: str = raw_data.source
    serving_size_g: float = raw_data.serving_size_g
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))
    food_items_edited_record = query.first()

    if food_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "brand": brand,
            "source": source,
            "barcode": barcode,
            "calories": calories,
            "protein_g": protein_g,
            "serving_size_g": serving_size_g,
        }.items():
            setattr(food_items_edited_record, key, value)

        db.commit()
        db.refresh(food_items_edited_record)

        food_items_edited_record = (
            food_items_edited_record.to_dict()
            if hasattr(food_items_edited_record, "to_dict")
            else vars(food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_edited_record": food_items_edited_record},
    }
    return res


async def delete_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_items_deleted = record_to_delete.to_dict()
    else:
        food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_deleted": food_items_deleted},
    }
    return res


async def post_recipe_ingredients(db: Session, raw_data: schemas.PostRecipeIngredients):
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit

    record_to_be_added = {
        "unit": unit,
        "quantity": quantity,
        "recipe_id": recipe_id,
        "food_item_id": food_item_id,
    }
    new_recipe_ingredients = models.RecipeIngredients(**record_to_be_added)
    db.add(new_recipe_ingredients)
    db.commit()
    db.refresh(new_recipe_ingredients)
    recipe_ingredients_inserted_record = new_recipe_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recipe_ingredients_inserted_record": recipe_ingredients_inserted_record
        },
    }
    return res


async def post_user_restrictions(db: Session, raw_data: schemas.PostUserRestrictions):
    user_id: int = raw_data.user_id
    restriction_id: int = raw_data.restriction_id

    record_to_be_added = {"user_id": user_id, "restriction_id": restriction_id}
    new_user_restrictions = models.UserRestrictions(**record_to_be_added)
    db.add(new_user_restrictions)
    db.commit()
    db.refresh(new_user_restrictions)
    user_restrictions_inserted_record = new_user_restrictions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_restrictions_inserted_record": user_restrictions_inserted_record
        },
    }
    return res


async def get_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    prep_time_minutes: int = convert_to_datetime(raw_data.prep_time_minutes)
    servings: int = raw_data.servings
    total_calories: float = raw_data.total_calories
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "servings": servings,
        "created_at": created_at,
        "instructions": instructions,
        "total_calories": total_calories,
        "prep_time_minutes": prep_time_minutes,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    prep_time_minutes: int = convert_to_datetime(raw_data.prep_time_minutes)
    servings: int = raw_data.servings
    total_calories: float = raw_data.total_calories
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "servings": servings,
            "created_at": created_at,
            "instructions": instructions,
            "total_calories": total_calories,
            "prep_time_minutes": prep_time_minutes,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()
        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    height_cm: float = raw_data.height_cm
    current_weight_kg: float = raw_data.current_weight_kg
    activity_level: str = raw_data.activity_level
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "height_cm": height_cm,
        "created_at": created_at,
        "is_premium": is_premium,
        "password_hash": password_hash,
        "activity_level": activity_level,
        "current_weight_kg": current_weight_kg,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    height_cm: float = raw_data.height_cm
    current_weight_kg: float = raw_data.current_weight_kg
    activity_level: str = raw_data.activity_level
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "height_cm": height_cm,
            "created_at": created_at,
            "is_premium": is_premium,
            "password_hash": password_hash,
            "activity_level": activity_level,
            "current_weight_kg": current_weight_kg,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def delete_users_id(db: Session, id: int):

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


async def get_meal_plan_entries(db: Session):

    query = db.query(models.MealPlanEntries)

    meal_plan_entries_all = query.all()
    meal_plan_entries_all = (
        [new_data.to_dict() for new_data in meal_plan_entries_all]
        if meal_plan_entries_all
        else meal_plan_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_entries_all": meal_plan_entries_all},
    }
    return res


async def get_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    log_entries_one = query.first()

    log_entries_one = (
        (
            log_entries_one.to_dict()
            if hasattr(log_entries_one, "to_dict")
            else vars(log_entries_one)
        )
        if log_entries_one
        else log_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_one": log_entries_one},
    }
    return res


async def put_recipe_ingredients_recipe_id(
    db: Session, raw_data: schemas.PutRecipeIngredientsRecipeId
):
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))
    recipe_ingredients_edited_record = query.first()

    if recipe_ingredients_edited_record:
        for key, value in {
            "unit": unit,
            "quantity": quantity,
            "recipe_id": recipe_id,
            "food_item_id": food_item_id,
        }.items():
            setattr(recipe_ingredients_edited_record, key, value)

        db.commit()
        db.refresh(recipe_ingredients_edited_record)

        recipe_ingredients_edited_record = (
            recipe_ingredients_edited_record.to_dict()
            if hasattr(recipe_ingredients_edited_record, "to_dict")
            else vars(recipe_ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_edited_record": recipe_ingredients_edited_record},
    }
    return res


async def delete_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipe_ingredients_deleted = record_to_delete.to_dict()
    else:
        recipe_ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_deleted": recipe_ingredients_deleted},
    }
    return res


async def post_meal_plan_entries(db: Session, raw_data: schemas.PostMealPlanEntries):
    user_id: int = raw_data.user_id
    plan_date: datetime.date = convert_to_datetime(raw_data.plan_date)
    meal_type: str = raw_data.meal_type
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    planned_quantity: float = raw_data.planned_quantity
    is_logged: int = raw_data.is_logged

    record_to_be_added = {
        "user_id": user_id,
        "is_logged": is_logged,
        "meal_type": meal_type,
        "plan_date": plan_date,
        "recipe_id": recipe_id,
        "food_item_id": food_item_id,
        "planned_quantity": planned_quantity,
    }
    new_meal_plan_entries = models.MealPlanEntries(**record_to_be_added)
    db.add(new_meal_plan_entries)
    db.commit()
    db.refresh(new_meal_plan_entries)
    meal_plan_entries_inserted_record = new_meal_plan_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "meal_plan_entries_inserted_record": meal_plan_entries_inserted_record
        },
    }
    return res


async def put_meal_plan_entries_id(db: Session, raw_data: schemas.PutMealPlanEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    plan_date: datetime.date = convert_to_datetime(raw_data.plan_date)
    meal_type: str = raw_data.meal_type
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    planned_quantity: float = raw_data.planned_quantity
    is_logged: int = raw_data.is_logged

    query = db.query(models.MealPlanEntries)
    query = query.filter(and_(models.MealPlanEntries.id == id))
    meal_plan_entries_edited_record = query.first()

    if meal_plan_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_logged": is_logged,
            "meal_type": meal_type,
            "plan_date": plan_date,
            "recipe_id": recipe_id,
            "food_item_id": food_item_id,
            "planned_quantity": planned_quantity,
        }.items():
            setattr(meal_plan_entries_edited_record, key, value)

        db.commit()
        db.refresh(meal_plan_entries_edited_record)

        meal_plan_entries_edited_record = (
            meal_plan_entries_edited_record.to_dict()
            if hasattr(meal_plan_entries_edited_record, "to_dict")
            else vars(meal_plan_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_entries_edited_record": meal_plan_entries_edited_record},
    }
    return res


async def put_dietary_restrictions_id(
    db: Session, raw_data: schemas.PutDietaryRestrictionsId
):
    id: int = raw_data.id
    name: str = raw_data.name
    type: str = raw_data.type
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.DietaryRestrictions)
    query = query.filter(and_(models.DietaryRestrictions.id == id))
    dietary_restrictions_edited_record = query.first()

    if dietary_restrictions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "created_at": created_at,
        }.items():
            setattr(dietary_restrictions_edited_record, key, value)

        db.commit()
        db.refresh(dietary_restrictions_edited_record)

        dietary_restrictions_edited_record = (
            dietary_restrictions_edited_record.to_dict()
            if hasattr(dietary_restrictions_edited_record, "to_dict")
            else vars(dietary_restrictions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "dietary_restrictions_edited_record": dietary_restrictions_edited_record
        },
    }
    return res


async def delete_dietary_restrictions_id(db: Session, id: int):

    query = db.query(models.DietaryRestrictions)
    query = query.filter(and_(models.DietaryRestrictions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        dietary_restrictions_deleted = record_to_delete.to_dict()
    else:
        dietary_restrictions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dietary_restrictions_deleted": dietary_restrictions_deleted},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_users(db: Session):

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


async def get_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    recipe_ingredients_one = query.first()

    recipe_ingredients_one = (
        (
            recipe_ingredients_one.to_dict()
            if hasattr(recipe_ingredients_one, "to_dict")
            else vars(recipe_ingredients_one)
        )
        if recipe_ingredients_one
        else recipe_ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_one": recipe_ingredients_one},
    }
    return res


async def delete_user_restrictions_user_id(db: Session, user_id: int):

    query = db.query(models.UserRestrictions)
    query = query.filter(and_(models.UserRestrictions.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_restrictions_deleted = record_to_delete.to_dict()
    else:
        user_restrictions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_deleted": user_restrictions_deleted},
    }
    return res


async def get_log_entries(db: Session):

    query = db.query(models.LogEntries)

    log_entries_all = query.all()
    log_entries_all = (
        [new_data.to_dict() for new_data in log_entries_all]
        if log_entries_all
        else log_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_all": log_entries_all},
    }
    return res


async def post_log_entries(db: Session, raw_data: schemas.PostLogEntries):
    user_id: int = raw_data.user_id
    logged_at: str = convert_to_datetime(raw_data.logged_at)
    meal_type: str = raw_data.meal_type
    food_item_id: int = raw_data.food_item_id
    recipe_id: int = raw_data.recipe_id
    quantity_logged: float = raw_data.quantity_logged
    unit_logged: str = raw_data.unit_logged

    record_to_be_added = {
        "user_id": user_id,
        "logged_at": logged_at,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "unit_logged": unit_logged,
        "food_item_id": food_item_id,
        "quantity_logged": quantity_logged,
    }
    new_log_entries = models.LogEntries(**record_to_be_added)
    db.add(new_log_entries)
    db.commit()
    db.refresh(new_log_entries)
    log_entries_inserted_record = new_log_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_inserted_record": log_entries_inserted_record},
    }
    return res


async def put_log_entries_id(db: Session, raw_data: schemas.PutLogEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    logged_at: str = convert_to_datetime(raw_data.logged_at)
    meal_type: str = raw_data.meal_type
    food_item_id: int = raw_data.food_item_id
    recipe_id: int = raw_data.recipe_id
    quantity_logged: float = raw_data.quantity_logged
    unit_logged: str = raw_data.unit_logged

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))
    log_entries_edited_record = query.first()

    if log_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "logged_at": logged_at,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "unit_logged": unit_logged,
            "food_item_id": food_item_id,
            "quantity_logged": quantity_logged,
        }.items():
            setattr(log_entries_edited_record, key, value)

        db.commit()
        db.refresh(log_entries_edited_record)

        log_entries_edited_record = (
            log_entries_edited_record.to_dict()
            if hasattr(log_entries_edited_record, "to_dict")
            else vars(log_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_edited_record": log_entries_edited_record},
    }
    return res


async def delete_log_entries_id(db: Session, id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        log_entries_deleted = record_to_delete.to_dict()
    else:
        log_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_deleted": log_entries_deleted},
    }
    return res


async def get_meal_plan_entries_id(db: Session, id: int):

    query = db.query(models.MealPlanEntries)
    query = query.filter(and_(models.MealPlanEntries.id == id))

    meal_plan_entries_one = query.first()

    meal_plan_entries_one = (
        (
            meal_plan_entries_one.to_dict()
            if hasattr(meal_plan_entries_one, "to_dict")
            else vars(meal_plan_entries_one)
        )
        if meal_plan_entries_one
        else meal_plan_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_entries_one": meal_plan_entries_one},
    }
    return res


async def get_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    food_items_one = query.first()

    food_items_one = (
        (
            food_items_one.to_dict()
            if hasattr(food_items_one, "to_dict")
            else vars(food_items_one)
        )
        if food_items_one
        else food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_one": food_items_one},
    }
    return res


async def delete_meal_plan_entries_id(db: Session, id: int):

    query = db.query(models.MealPlanEntries)
    query = query.filter(and_(models.MealPlanEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plan_entries_deleted = record_to_delete.to_dict()
    else:
        meal_plan_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_entries_deleted": meal_plan_entries_deleted},
    }
    return res


async def get_recipe_ingredients(db: Session):

    query = db.query(models.RecipeIngredients)

    recipe_ingredients_all = query.all()
    recipe_ingredients_all = (
        [new_data.to_dict() for new_data in recipe_ingredients_all]
        if recipe_ingredients_all
        else recipe_ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_all": recipe_ingredients_all},
    }
    return res


async def put_user_restrictions_user_id(
    db: Session, raw_data: schemas.PutUserRestrictionsUserId
):
    user_id: int = raw_data.user_id
    restriction_id: int = raw_data.restriction_id

    query = db.query(models.UserRestrictions)
    query = query.filter(and_(models.UserRestrictions.user_id == user_id))
    user_restrictions_edited_record = query.first()

    if user_restrictions_edited_record:
        for key, value in {
            "user_id": user_id,
            "restriction_id": restriction_id,
        }.items():
            setattr(user_restrictions_edited_record, key, value)

        db.commit()
        db.refresh(user_restrictions_edited_record)

        user_restrictions_edited_record = (
            user_restrictions_edited_record.to_dict()
            if hasattr(user_restrictions_edited_record, "to_dict")
            else vars(user_restrictions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_restrictions_edited_record": user_restrictions_edited_record},
    }
    return res


async def get_dietary_restrictions_id(db: Session, id: int):

    query = db.query(models.DietaryRestrictions)
    query = query.filter(and_(models.DietaryRestrictions.id == id))

    dietary_restrictions_one = query.first()

    dietary_restrictions_one = (
        (
            dietary_restrictions_one.to_dict()
            if hasattr(dietary_restrictions_one, "to_dict")
            else vars(dietary_restrictions_one)
        )
        if dietary_restrictions_one
        else dietary_restrictions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dietary_restrictions_one": dietary_restrictions_one},
    }
    return res

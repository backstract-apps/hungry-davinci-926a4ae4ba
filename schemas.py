from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[float]=None
    current_weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[float]=None
    current_weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class DietaryRestrictions(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[Any]=None


class ReadDietaryRestrictions(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserRestrictions(BaseModel):
    user_id: int
    restriction_id: int


class ReadUserRestrictions(BaseModel):
    user_id: int
    restriction_id: int
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    servings: Optional[int]=None
    total_calories: Optional[float]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    servings: Optional[int]=None
    total_calories: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    logged_at: Optional[Any]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_logged: Optional[float]=None
    unit_logged: Optional[str]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    logged_at: Optional[Any]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_logged: Optional[float]=None
    unit_logged: Optional[str]=None
    class Config:
        from_attributes = True


class MealPlanEntries(BaseModel):
    user_id: Optional[int]=None
    plan_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    planned_quantity: Optional[float]=None
    is_logged: Optional[int]=None


class ReadMealPlanEntries(BaseModel):
    user_id: Optional[int]=None
    plan_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    planned_quantity: Optional[float]=None
    is_logged: Optional[int]=None
    class Config:
        from_attributes = True




class PostDietaryRestrictions(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    brand: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserRestrictions(BaseModel):
    user_id: Optional[int]=None
    restriction_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    servings: Optional[int]=None
    total_calories: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_minutes: Optional[int]=None
    servings: Optional[int]=None
    total_calories: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[Any]=None
    current_weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[Any]=None
    current_weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlanEntries(BaseModel):
    user_id: Optional[int]=None
    plan_date: Optional[Any]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    planned_quantity: Optional[Any]=None
    is_logged: Optional[int]=None

    class Config:
        from_attributes = True



class PutMealPlanEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    plan_date: Optional[Any]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    planned_quantity: Optional[Any]=None
    is_logged: Optional[int]=None

    class Config:
        from_attributes = True



class PutDietaryRestrictionsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    logged_at: Optional[str]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_logged: Optional[Any]=None
    unit_logged: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    logged_at: Optional[str]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    quantity_logged: Optional[Any]=None
    unit_logged: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserRestrictionsUserId(BaseModel):
    user_id: Optional[int]=None
    restriction_id: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserRestrictionsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_restrictions_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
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


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteDietaryRestrictionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_dietary_restrictions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUserRestrictionsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_restrictions_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlanEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plan_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlanEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plan_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDietaryRestrictionsIdQueryParams(BaseModel):
    """Query parameter validation for get_dietary_restrictions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

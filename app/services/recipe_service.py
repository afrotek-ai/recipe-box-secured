"""Business rules for recipes: who may see, create, change and delete what.

Every read and write goes through the ORM session.
"""

from sqlalchemy.exc import IntegrityError

from ..extensions import db
from ..models import Recipe, Favorite
from . import ServiceError


def is_owner_or_admin(user, recipe):
    return user is not None and (
        user["id"] == recipe.user_id or user["role"] == "admin"
    )


def list_recipes(user):
    """Public recipes for everyone; a logged-in user also sees their own private
    ones; an admin sees everything."""
    query = db.select(Recipe).order_by(Recipe.id)
    if user is None:
        query = query.where(Recipe.is_public == 1)
    elif user["role"] != "admin":
        query = query.where((Recipe.is_public == 1) | (Recipe.user_id == user["id"]))
    return [recipe.to_dict() for recipe in db.session.scalars(query)]


def _find(recipe_id):
    recipe = db.session.get(Recipe, recipe_id)
    if recipe is None:
        raise ServiceError("recipe not found", 404)
    return recipe


def get_recipe(recipe_id, user):
    recipe = _find(recipe_id)
    if not recipe.is_public:
        if user is None:
            raise ServiceError("authentication required", 401)
        if not is_owner_or_admin(user, recipe):
            raise ServiceError("this recipe is private", 403)
    return recipe.to_dict()


def _commit_or_conflict():
    """Make the change permanent; a duplicate title rolls it back as a 409."""
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        raise ServiceError("a recipe with that title already exists", 409)


def create_recipe(data, user):
    if not data or not data.get("title") or not data.get("ingredients"):
        raise ServiceError("title and ingredients are required", 400)

    # temporary - for "FOREIGN KEY constraint failed"
    print("DEBUG create_recipe: user from token:", user)    # user printed (does it have an id?)

    recipe = Recipe(
        title=data["title"],
        ingredients=data["ingredients"],
        instructions=data.get("instructions", ""),
        is_public=1 if data.get("is_public", True) else 0,
        user_id=user["id"],
    )

    # temporary - for "FOREIGN KEY constraint failed"
    print("DEBUG create_recipe: recipe.user_id before commit:", recipe.user_id)   #  recipe.user_id printed (is it some nonsense like 9999?)

    db.session.add(recipe)
    _commit_or_conflict()
    return recipe.to_dict()

def list_my_recipes(user):
    # user is g.current_user from the route
    user_id = user["id"]

    # Option 1: filter directly by user_id
    recipes = Recipe.query.filter_by(user_id=user_id).all()   #  = “all recipes whose user_id equals this user’s id”.

    return [recipe.to_dict() for recipe in recipes]


def update_recipe(recipe_id, data, user):
    recipe = _find(recipe_id)
    if not is_owner_or_admin(user, recipe):
        raise ServiceError("you can only edit your own recipes", 403)
    if not data:
        raise ServiceError("a JSON body is required", 400)
    changed = False
    for column in ("title", "ingredients", "instructions"):
        if column in data:
            setattr(recipe, column, data[column])
            changed = True
    if "is_public" in data:
        recipe.is_public = 1 if data["is_public"] else 0
        changed = True
    if not changed:
        raise ServiceError("nothing to update", 400)
    _commit_or_conflict()
    return recipe.to_dict()


def delete_recipe(recipe_id, user):
    recipe = _find(recipe_id)
    if not is_owner_or_admin(user, recipe):
        raise ServiceError("you can only delete your own recipes", 403)
    db.session.delete(recipe)
    db.session.commit()

def favorite_recipe(recipe_id, user):
    # 1. Find recipe (or 404)
    recipe = _find(recipe_id)

    # 2. Enforce visibility rules (same as get_recipe)
    if not recipe.is_public:
        if user is None:
            raise ServiceError("authentication required", 401)
        if not is_owner_or_admin(user, recipe):
            raise ServiceError("this recipe is private", 403)

    user_id = user["id"]

    # 3. Look for existing Favorite row for this user/recipe
    existing_favorite = Favorite.query.filter_by(
        user_id=user_id,
        recipe_id=recipe.id,
    ).first()

    # 4. If not found, create it, add to session, commit
    if existing_favorite is None:
        favorite = Favorite(user_id=user_id, recipe_id=recipe.id)
        db.session.add(favorite)
        db.session.commit()
    else:
        favorite = existing_favorite

    # 5. Return a small summary dict
    return {
        "recipe_id": recipe.id,
        "user_id": user_id,
        "favorited": True,
    }


def list_favorite_recipes(user):
    user_id = user["id"]

    query = (
        db.select(Recipe)
        .join(Favorite, Favorite.recipe_id == Recipe.id)
        .where(Favorite.user_id == user_id)
        .order_by(Recipe.id)
    )

    return [recipe.to_dict() for recipe in db.session.scalars(query)]


def unfavorite_recipe(recipe_id, user):
    # 1. Find recipe (or 404)
    recipe = _find(recipe_id)

    # 2. Enforce visibility rules (same as get_recipe)
    if not recipe.is_public:
        if user is None:
            raise ServiceError("authentication required", 401)
        if not is_owner_or_admin(user, recipe):
            raise ServiceError("this recipe is private", 403)

    user_id = user["id"]

    # 3. Look for existing Favorite row for this user/recipe
    existing_favorite = Favorite.query.filter_by(
        user_id=user_id,
        recipe_id=recipe.id,
    ).first()

    # 4. If it exists, delete it and commit. If not, do nothing.
    if existing_favorite is not None:
        db.session.delete(existing_favorite)
        db.session.commit()

    # 5. No body needed; route will send back 204
    return None

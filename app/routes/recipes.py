from flask import Blueprint, g, jsonify, request
from ..middleware import login_required
from ..services import recipe_service
from ..extensions import cache, limiter
import asyncio
import httpx
import time

recipes_bp = Blueprint("recipes", __name__)

@recipes_bp.get("")
@login_required
def list_recipes():
    cached = cache.get("recipes:list")
    if cached is not None:
        return jsonify(cached)
    
    recipes = recipe_service.list_recipes(g.current_user)
    cache.set("recipes:list", recipes, timeout=60)
    return jsonify(recipes)


@recipes_bp.post("/<int:recipe_id>/favorite")
@limiter.limit("10 per minute")
@login_required
def favorite_recipe_route(recipe_id):
    result = recipe_service.favorite_recipe(recipe_id, g.current_user)
    return jsonify(result), 201

@recipes_bp.get("/favorites")
@login_required
def list_favorite_recipes():
    recipes = recipe_service.list_favorite_recipes(g.current_user)
    return jsonify(recipes), 200

@recipes_bp.delete("/<int:recipe_id>/favorite")
@login_required
def unfavorite_recipe_route(recipe_id):
    recipe_service.unfavorite_recipe(recipe_id, g.current_user)
    return "", 204

@recipes_bp.get("/<int:recipe_id>")
@login_required
def get_recipe(recipe_id):
    return jsonify(recipe_service.get_recipe(recipe_id, g.current_user))

@recipes_bp.post("")
@login_required
def create_recipe():
    # create in DB
    recipe = recipe_service.create_recipe(request.get_json(silent=True), g.current_user)
    # clear the cached list, because it's now stale
    cache.delete("recipes:list")
    # return the new recipe
    return jsonify(recipe), 201

@recipes_bp.get("/mine")    # URL /recipes/mine, method GET
@login_required             # same auth decorator you use for create
def list_my_recipes():
    recipes = recipe_service.list_my_recipes(g.current_user)    # calls the service you just wrote
    return jsonify(recipes), 200    # send the list back as JSON

@recipes_bp.patch("/<int:recipe_id>")
@login_required
def update_recipe(recipe_id):
    data = request.get_json(silent=True)
    # clear the cached list, because it's now stale
    cache.delete("recipes:list")
    return jsonify(recipe_service.update_recipe(recipe_id, data, g.current_user))

@recipes_bp.delete("/<int:recipe_id>")
@login_required
def delete_recipe(recipe_id):
    recipe_service.delete_recipe(recipe_id, g.current_user)
    # clear the cached list, because it's now stale
    cache.delete("recipes:list")
    return "", 204

@recipes_bp.get("/async-nutrition-demo")
@login_required
async def async_nutrition_demo():
    start = asyncio.get_event_loop().time()
    async with httpx.AsyncClient() as client:
        c1 = client.get("http://localhost:5001/nutrition/milk")
        c2 = client.get("http://localhost:5001/nutrition/milk")
        c3 = client.get("http://localhost:5001/nutrition/milk")

        r1, r2, r3 = await asyncio.gather(c1, c2, c3)

        #recipes = recipe_service.list_recipes(g.current_user)
        #time.sleep(2)   #blocking pause

    end = asyncio.get_event_loop().time()
    elapsed = end - start

    return jsonify({
        "elapsed_seconds": elapsed,
        "nutrition": [
            r1.json(),
            r2.json(),
            r3.json(),
        ]
    })



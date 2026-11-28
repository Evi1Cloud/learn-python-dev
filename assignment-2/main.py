from fastapi import FastAPI, Response

from database import get_categories, get_category

app = FastAPI()


@app.get("/categories")
def list_categories():
    return get_categories()


@app.get("/categories/{category_id}")
def category_info(category_id: int):
    category = get_category(category_id)
    if category is None:
        return Response(content="Сategory not found", status_code=404)
    return category

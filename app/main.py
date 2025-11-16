from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(
    title="FastAPI Test Task",
    description="Простое CRUD API для теста",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


class ItemBase(BaseModel):
    name:str
    description: Optional[str] = None

class ItemCreate(ItemBase):
    """Создание сущности"""
    pass

class ItemUpdate(ItemBase):
    """Обновление сущности"""
    name: Optional[str] = None
    description: Optional[str] = None

class Item(ItemBase):
    """Сущность"""
    id:int

#хранилище данных в памяти 
#пустой
# items_db: dict[int, dict] = {}
# next_id = 1

#с 3 данными
items_db: dict[int, dict] = {
    1: {"id": 1, "name": "Laptop", "description": "Powerful device"},
    2: {"id": 2, "name": "Phone", "description": "Smartphone with camera"},
    3: {"id": 3, "name": "Book", "description": "Fantasy novel"},
}

next_id: int = 4

def get_next_id() -> int:
    global next_id
    current_id = next_id
    next_id += 1
    return current_id

@app.get("/", summary="API TEST", description="Проверка работоспособности API")
def read_root():
    return {"message": "API is working"}

@app.get("/items",
         response_model=List[Item],
         summary="Получить список сущностей",)
def list_items(
    name: Optional[str] = Query(
            None,
            description="Фильтр по имени сущности"
        ),
    skip: int = Query(
            0,
            ge=0,
            description="Количество пропускаемых сущностей"
        ),
    limit: int = Query(
            10,
            ge=1,
            le=100,
            description="Максимальное количество возвращаемых сущностей"
        ),
):
    """Возвращает список сущностей."""
    items_list = list(items_db.values())
    if name:
        items_list = [
            item for item in items_list if item["name"].lower() == name.lower()
        ]
    items_list = items_list[skip:skip+limit]

    return items_list

@app.get("/items/{item_id}",
         response_model=Item,
         summary="Получить сущность по id",
         )
def get_item(item_id:int):
    """Возвращает сущность по id."""
    item = items_db.get(item_id)
    if not item:
        raise HTTPException(status_code=404, 
                            detail="Item not found")
    return item

@app.post("/items",
          response_model=Item,
          status_code=201,
          summary="Создать сущность",
        )
def create_item(new_item:ItemCreate):
    """Создает новую сущность."""
    item_id= get_next_id()
    item_dict = new_item.dict()
    item_dict["id"] = item_id
    items_db[item_id] = item_dict
    return item_dict

@app.put("/items/{item_id}",
         response_model=Item,
         summary="Обновить сущность по id",
         )
def updete_item(item_id:int, item_update:ItemUpdate):
    """Обновляет сущность по id."""
    item = items_db.get(item_id)
    if not item:
        raise HTTPException(status_code=404,
                            detail="Item not found")
    
    update_data = item_update.dict(exclude_unset=True)
    item.update(update_data)
    items_db[item_id] = item
    return item

@app.delete("/items/{item_id}",
            status_code=204,
            summary="Удалить сущность по id",
            )
def delete_item(item_id:int):
    """Удаление сущности по id."""
    item = items_db.get(item_id)
    if not item:
        raise HTTPException(status_code=404,
                            detail="Item not found")
    del items_db[item_id]
    return None
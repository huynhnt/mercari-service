from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from mercapi import Mercapi
from mercapi.requests.search import SearchRequestData

app = FastAPI()
m = Mercapi()

class InputItem(BaseModel):
    url: str
    row_number: int
    item: str
    facebook: str

class OutputItem(BaseModel):
    url: str
    row_number: int
    item: str
    facebook: str
    status: str

class SearchItemResult(BaseModel):
    name: str
    price: str
    url: str

class SearchResponse(BaseModel):
    num_found: int
    items: List[SearchItemResult]

@app.post("/item", response_model=List[OutputItem])
async def get_status(data: List[InputItem]):
    results = []
    for item in data:
        try:
            item_id = item.url.strip().split("/")[-1]
            details = await m.item(item_id)
            status = details.status  # <-- dùng property status của Item object

            results.append({
                "url": item.url,
                "row_number": item.row_number,
                "item": item.item,
                "facebook": item.facebook,
                "status": status
            })
        except Exception as e:
            results.append({
                "url": item.url,
                "row_number": item.row_number,
                "item": item.item,
                "facebook": item.facebook,
                "status": f"error: {str(e)}"
            })
    return results

@app.get("/search", response_model=SearchResponse)
async def search_items(query: str, on_sale: bool = False):
    try:
        status_list = [SearchRequestData.Status.STATUS_ON_SALE] if on_sale else []
        results = await m.search(query, status=status_list)
        
        items = []
        for item in results.items:
            items.append({
                "name": item.name,
                "price": str(item.price),
                "url": f"https://jp.mercari.com/item/{item.id_}"
            })
            
        return {
            "num_found": results.meta.num_found,
            "items": items
        }
    except Exception as e:
        return {"num_found": 0, "items": []}

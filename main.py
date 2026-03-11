from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

# Create FastAPI app
app = FastAPI()

# Data model using Pydantic
class Tea(BaseModel):
    id: int
    name: str
    origin: str

# In-memory database (list)
teas: List[Tea] = []

# Root API
@app.get("/")
def read_root():
    return {"message": "Welcome to the Tea API"}

# Get all teas
@app.get("/teas")
def get_teas():
    return teas

# Add new tea
@app.post("/teas")
def add_tea(tea: Tea):
    teas.append(tea)
    return {
        "message": "Tea added successfully",
        "tea": tea
    }

# Update tea
@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            updated_tea.id = tea_id   # keep same id
            teas[index] = updated_tea
            return {
                "message": "Tea updated successfully",
                "tea": updated_tea
            }
    return {"error": "Tea not found"}

# Delete tea
@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted_tea = teas.pop(index)
            return {
                "message": "Tea deleted successfully",
                "tea": deleted_tea
            }
    return {"error": "Tea not found"}


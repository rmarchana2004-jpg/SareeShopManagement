from fastapi import FastAPI, Request, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil
import pandas as pd

from sqlalchemy.orm import Session
from app.database import get_db
from app import crud

from app.database import engine
from app import models
from app.inventory import router as inventory_router
from app.sales import router as sales_router
from app.dashboard import router as dashboard_router
from app.analytics import router as analytics_router

app = FastAPI(title="Saree Shop Management")
app.include_router(inventory_router)
app.include_router(sales_router)
app.include_router(dashboard_router)
app.include_router(analytics_router)

models.Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request,
        name="home.html",
        context={
            "request": request
        }
    )
@app.post("/upload_inventory")
async def upload_inventory(file: UploadFile = File(...)):

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    df = pd.read_excel(file_path)

    db = next(get_db())

    for _, row in df.iterrows():
        crud.add_inventory(db, row)

    return {
        "message": "Inventory uploaded and saved to database successfully"
    }
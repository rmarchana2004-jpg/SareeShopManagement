from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/sales", response_class=HTMLResponse)
async def sales_page(request: Request, db: Session = Depends(get_db)):

    sales = crud.get_sales(db)

    return templates.TemplateResponse(
        request=request,
        name="sales.html",
        context={
            "request": request,
            "sales": sales
        }
    )
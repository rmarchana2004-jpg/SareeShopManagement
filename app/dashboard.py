from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(
    request: Request,
    db: Session = Depends(get_db)
):

    total_products = crud.get_total_products(db)
    total_sales = crud.get_total_sales(db)
    total_revenue = crud.get_total_revenue(db)
    total_profit = crud.get_total_profit(db)
    low_stock = crud.get_low_stock_count(db)
    top_product = crud.get_top_selling_product(db)

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "total_products": total_products,
            "total_sales": total_sales,
            "total_revenue": total_revenue,
            "total_profit": total_profit,
            "low_stock": low_stock,
            "top_product": top_product
        }
    )
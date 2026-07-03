from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# ---------------------------------------
# Sales Page
# ---------------------------------------
@router.get("/sales", response_class=HTMLResponse)
async def sales_page(
    request: Request,
    product_id: str = "",
    db: Session = Depends(get_db)
):

    sales = crud.get_sales(db)

    product = None

    if product_id:
        product = crud.get_product(db, product_id)

    return templates.TemplateResponse(
        request=request,
        name="sales.html",
        context={
            "request": request,
            "sales": sales,
            "product": product,
            "product_id": product_id
        }
    )


# ---------------------------------------
# Save Sale
# ---------------------------------------
@router.post("/add_sale")
async def add_sale(

    product_id: str = Form(...),
    sale_date: str = Form(...),
    quantity: int = Form(...),
    actual_selling_price: float = Form(...),

    db: Session = Depends(get_db)
):

    data = {
        "product_id": product_id,
        "sale_date": sale_date,
        "quantity": quantity,
        "actual_selling_price": actual_selling_price
    }

    crud.add_sale(db, data)

    return RedirectResponse(
        url="/sales",
        status_code=303
    )
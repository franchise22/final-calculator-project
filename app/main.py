from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Calculation
from app.schemas import CalculationRequest, CalculationResponse
from app.calculations import calculate


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Advanced Calculator",
    lifespan=lifespan
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post(
    "/calculate",
    response_model=CalculationResponse,
    status_code=201
)
def perform_calculation(
    data: CalculationRequest,
    db: Session = Depends(get_db)
):
    try:
        result = calculate(
            data.operand1,
            data.operand2,
            data.operation
        )

    except (ValueError, OverflowError, ZeroDivisionError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    record = Calculation(
        operand1=data.operand1,
        operand2=data.operand2,
        operation=data.operation,
        result=result
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record


@app.get(
    "/history",
    response_model=list[CalculationResponse]
)
def get_history(db: Session = Depends(get_db)):
    return (
        db.query(Calculation)
        .order_by(Calculation.id.desc())
        .limit(50)
        .all()
    )
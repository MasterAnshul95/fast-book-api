from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.schemas.car_schema import CarCreate,CarResponse
from app.services import car_service
from app.core.database import get_db

router = APIRouter(prefix="/cars",tags=["Cars"])

#  craete car router
@router.post("/",response_model=CarResponse)
def create_car_router(data:CarCreate,db:Session = Depends(get_db)):
    return car_service.create_car(db,data)

# get all cars 
@router.get("/",response_model=list[CarResponse])
def get_all_cars_router(db:Session = Depends(get_db)):
    return car_service.get_cars(db)

# get car by id 
@router.get("/{id}",response_model=CarResponse)
def get_car_by_id_router(id:int,db:Session = Depends(get_db)):
    return car_service.get_car_by_id(db,id)

#  update car 
@router.put("/{id}",response_model=CarResponse)
def update_car(id:int,data:CarCreate,db:Session = Depends(get_db)):
    return car_service.update_car(db,id,data)

#  delete car 
@router.delete("/{id}",response_model=CarResponse)
def delete_car_router(id:int,db:Session = Depends(get_db)):
    return car_service.delete_car(db,id)
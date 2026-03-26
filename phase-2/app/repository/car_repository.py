from sqlalchemy.orm import Session
from app.models.car_model import Car

# create car
def create_car(db:Session,data):
    create = Car(**data.dict())
    db.add(create)
    db.commit()
    db.refresh(create)

    return create

# get all cars 
def get_cars(db:Session):
    return db.query(Car).all()

# get car by id 
def get_cars_by_id(db:Session,id:int):
    return db.query(Car).filter(Car.id == id).first()

# update car
def update_car(db:Session,id:int,data):
    updated = db.query(Car).filter(Car.id == id).first()
    if not updated:
        return None
    for key,value in data.dict().items():
        setattr(updated,key,value)
        db.commit()
        db.refresh(updated)
        return updated

#  delete car 
def delete_car(db:Session,id:int):
    deleted = db.query(Car).filter(Car.id == id).first()
    if not deleted:
        return None
    db.delete(deleted)
    db.commit()
    return deleted

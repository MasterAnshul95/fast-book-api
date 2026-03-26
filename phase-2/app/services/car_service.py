from fastapi import HTTPException
from app.repository import car_repository

#  create car
def create_car(db,data):
    return car_repository.create_car(db,data)

# get all cars 
def get_cars(db):
    return car_repository.get_cars(db)

# get car by id 
def get_car_by_id(db,id):
    return car_repository.get_cars_by_id(db,id)

# update car
def update_car(db,id,data):
    return car_repository.update_car(db,id,data)

#  delete car 
def delete_car(db,id):
    return car_repository.delete_car(db,id)
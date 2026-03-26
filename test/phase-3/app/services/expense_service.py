from app.repository import expense_repository

# create expense service
def create_expense(db,data,user_id):
    return expense_repository.create_expense(db,data,user_id)

# get all
def get_all(db,user_id):
    return expense_repository.get_all_expenses(db,user_id)

# by id get
def get_id_expense(db,id):
    return expense_repository.get_expense_by_id(db,id)

# update id
def update_by_id(db,data,id):
    return expense_repository.update_expense(db,id,data)

# delete id
def delete_by_id(db,id):
    return expense_repository.delete_expense(db,id)

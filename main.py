from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Giả lập một cơ sở dữ liệu tạm thời trong bộ nhớ
db_users = [
    {"id": 1, "name": "Huyen Nguyen", "birth_year": 2002, "gender": "Female"},
    {"id": 2, "name": "Nick TechLead", "birth_year": 1998, "gender": "Male"}
]

# Định nghĩa cấu trúc dữ liệu gửi lên (Schema)
class User(BaseModel):
    id: int
    name: str
    birth_year: int
    gender: str

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Tu Vi Chatbot CRUD API is running"}

# 1. READ ALL - Lấy danh sách toàn bộ người dùng (GET)
@app.get("/users", response_model=List[dict])
def get_all_users():
    return db_users

# 2. CREATE - Thêm người dùng mới (POST)
@app.post("/users")
def create_user(user: User):
    for u in db_users:
        if u["id"] == user.id:
            raise HTTPException(status_code=400, detail="ID already exists")
    db_users.append(user.dict())
    return {"message": "User created successfully", "data": user}

# 3. UPDATE - Cập nhật thông tin người dùng (PUT)
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for index, u in enumerate(db_users):
        if u["id"] == user_id:
            db_users[index] = updated_user.dict()
            return {"message": f"User {user_id} updated successfully", "data": updated_user}
    raise HTTPException(status_code=404, detail="User not found")

# 4. DELETE - Xóa người dùng khỏi hệ thống (DELETE)
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for index, u in enumerate(db_users):
        if u["id"] == user_id:
            db_users.pop(index)
            return {"message": f"User {user_id} deleted successfully"}
    raise HTTPException(status_code=404, detail="User not found")

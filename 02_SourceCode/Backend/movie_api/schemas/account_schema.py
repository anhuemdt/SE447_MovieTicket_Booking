from pydantic import BaseModel
from typing import Optional

# Schema cho dữ liệu đầu vào (Input) khi đăng nhập
class AccountLogin(BaseModel):
    Username: str
    Password: str

# Schema cho dữ liệu trả về (Output) sau khi đăng nhập thành công
class AccountResponse(BaseModel):
    ID: int
    Username: str
    LoaiTaiKhoan: str # Rất quan trọng cho phân quyền
    
    # Cho phép Pydantic đọc dữ liệu từ một object ORM (SQLAlchemy)
    class Config:
        orm_mode = True
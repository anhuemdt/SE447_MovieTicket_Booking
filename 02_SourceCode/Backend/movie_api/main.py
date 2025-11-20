from fastapi import FastAPI
from .routers import auth # Import router Đăng nhập
from .database import Base, engine 
from . import models # Import models để đảm bảo các lớp Entity được tải

# Lệnh này sẽ tạo các bảng trong Database nếu chúng chưa tồn tại
# (Chỉ dùng cho mục đích phát triển. Trong thực tế, nên dùng Migration)
models.Base.metadata.create_all(bind=engine) 

# Khởi tạo ứng dụng FastAPI
app = FastAPI(
    title="Movie Ticket Booking API",
    description="API cho đồ án Quản lý và Đặt vé xem phim (FastAPI + MySQL)",
    version="1.0.0"
)

# Endpoint kiểm tra sức khỏe hệ thống
@app.get("/")
def read_root():
    return {"message": "Welcome to Movie Ticket Booking API (FastAPI)"}

# ĐĂNG KÝ ROUTER
# Thêm các API liên quan đến Đăng nhập/Phân quyền
app.include_router(auth.router)
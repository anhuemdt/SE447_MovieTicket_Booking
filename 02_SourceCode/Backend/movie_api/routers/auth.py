from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models
from ..schemas import account_schema
from ..database import SessionLocal # Dùng để kết nối Database

router = APIRouter(
    prefix="/auth", # Tiền tố cho các API trong file này
    tags=["Authentication"]
)

# Hàm Dependency để lấy Session Database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# API Đăng nhập
@router.post("/login", response_model=account_schema.AccountResponse)
def login_for_access_token(
    user_data: account_schema.AccountLogin, 
    db: Session = Depends(get_db)
):
    # 1. Tìm tài khoản trong Database
    account = db.query(models.Account).filter(
        models.Account.Username == user_data.Username
    ).first()

    if not account:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tên đăng nhập không tồn tại",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 2. Kiểm tra mật khẩu (Hiện tại chỉ so sánh chuỗi, sau này cần dùng thư viện mã hóa)
    # Tạm thời: PasswordHash = Password
    if user_data.Password != account.PasswordHash: 
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Mật khẩu không chính xác",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 3. Trả về thông tin tài khoản (Không trả về PasswordHash)
    return account
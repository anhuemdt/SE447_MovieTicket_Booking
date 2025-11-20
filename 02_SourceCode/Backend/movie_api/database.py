from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# CHUỖI KẾT NỐI ĐÃ CẬP NHẬT
# Format: "mysql+pymysql://root:123456@localhost/QuanLyDatVeXemPhim"
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:123456@localhost/QuanLyDatVeXemPhim" 
# Lưu ý: Đảm bảo tên database (QuanLyDatVeXemPhim) đã được tạo trong MySQL

engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
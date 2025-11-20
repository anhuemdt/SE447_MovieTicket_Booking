from sqlalchemy import Column, Integer, String, Float, DateTime, Date, ForeignKey, Text, DECIMAL, UniqueConstraint
from sqlalchemy.orm import relationship
# SỬA LỖI Ở ĐÂY: Dùng absolute import thay vì relative import
from movie_api.database import Base 

# =================================================================
# 1. TAIKHOAN (Accounts)
# ... (Phần còn lại giữ nguyên)
class Account(Base):
    __tablename__ = "TAIKHOAN" # Ánh xạ đến bảng TAIKHOAN trong CSDL

    ID = Column(Integer, primary_key=True, index=True)
    Username = Column(String(50), unique=True, nullable=False)
    PasswordHash = Column(String(255), nullable=False)
    LoaiTaiKhoan = Column(String(10), nullable=False) # 'Admin', 'Staff', 'Client'

    # Định nghĩa mối quan hệ (ví dụ: một tài khoản có thể là của một khách hàng)
    customer = relationship("Customer", back_populates="account", uselist=False)

# 2. Bảng KHACHHANG
class Customer(Base):
    __tablename__ = "KHACHHANG"

    ID = Column(Integer, primary_key=True, index=True)
    ID_TaiKhoan = Column(Integer, ForeignKey("TAIKHOAN.ID"), unique=True)
    TenKhachHang = Column(String(100), nullable=False)
    Email = Column(String(100), unique=True)
    DienThoai = Column(String(15))
    DiemTichLuy = Column(Integer, default=0)

    # Mối quan hệ với bảng TAIKHOAN và DATVE
    account = relationship("Account", back_populates="customer")
    bookings = relationship("Booking", back_populates="customer")

# 3. Bảng PHIM
class Movie(Base):
    __tablename__ = "PHIM"

    ID = Column(Integer, primary_key=True, index=True)
    TenPhim = Column(String(255), nullable=False)
    TheLoai = Column(String(100))
    ThoiLuong = Column(Integer)
    NgayKhoiChieu = Column(Date)
    MoTa = Column(Text)
    PosterURL = Column(String(255))
    
    showtimes = relationship("Showtime", back_populates="movie")

# 4. Bảng PHONGCHIEU
class CinemaRoom(Base):
    __tablename__ = "PHONGCHIEU"

    ID = Column(Integer, primary_key=True, index=True)
    TenPhong = Column(String(50), nullable=False)
    SoLuongGhe = Column(Integer, nullable=False)

# 5. Bảng SUATCHIEU
class Showtime(Base):
    __tablename__ = "SUATCHIEU"

    ID = Column(Integer, primary_key=True, index=True)
    ID_Phim = Column(Integer, ForeignKey("PHIM.ID"), nullable=False)
    ID_PhongChieu = Column(Integer, ForeignKey("PHONGCHIEU.ID"), nullable=False)
    ThoiGianBatDau = Column(DateTime, nullable=False)
    GiaVeCoBan = Column(Float, nullable=False)

    movie = relationship("Movie", back_populates="showtimes")
    
# ... (Bạn sẽ tiếp tục tạo các lớp cho các bảng còn lại như GHE, DATVE, VE, KHUYENMAI)
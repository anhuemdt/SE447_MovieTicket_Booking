-- Kiểm tra và tạo database nếu chưa tồn tại
CREATE DATABASE IF NOT EXISTS QuanLyDatVeXemPhim;
USE QuanLyDatVeXemPhim;

-- Bảng 1: TAIKHOAN (Quản lý đăng nhập và phân quyền)
CREATE TABLE TAIKHOAN (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    Username VARCHAR(50) UNIQUE NOT NULL,
    PasswordHash VARCHAR(255) NOT NULL, -- Cần mã hóa mật khẩu khi lưu
    LoaiTaiKhoan VARCHAR(10) NOT NULL -- 'Admin', 'Staff', 'Client'
);

-- Bảng 2: KHACHHANG
CREATE TABLE KHACHHANG (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    ID_TaiKhoan INT UNIQUE,
    TenKhachHang VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    DienThoai VARCHAR(15),
    DiemTichLuy INT DEFAULT 0,
    FOREIGN KEY (ID_TaiKhoan) REFERENCES TAIKHOAN(ID)
);

-- Bảng 3: PHIM
CREATE TABLE PHIM (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    TenPhim VARCHAR(255) NOT NULL,
    TheLoai VARCHAR(100),
    ThoiLuong INT, -- Đơn vị: phút
    NgayKhoiChieu DATE,
    MoTa TEXT,
    PosterURL VARCHAR(255) -- Đường dẫn đến áp phích phim
);

-- Bảng 4: PHONGCHIEU
CREATE TABLE PHONGCHIEU (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    TenPhong VARCHAR(50) NOT NULL,
    SoLuongGhe INT NOT NULL
);

-- Bảng 5: SUATCHIEU
CREATE TABLE SUATCHIEU (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    ID_Phim INT NOT NULL,
    ID_PhongChieu INT NOT NULL,
    ThoiGianBatDau DATETIME NOT NULL,
    GiaVeCoBan DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (ID_Phim) REFERENCES PHIM(ID),
    FOREIGN KEY (ID_PhongChieu) REFERENCES PHONGCHIEU(ID)
);

-- Bảng 6: GHE (Mô tả chi tiết từng ghế trong phòng)
CREATE TABLE GHE (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    ID_PhongChieu INT NOT NULL,
    TenGhe VARCHAR(10) NOT NULL, -- Ví dụ: 'A1', 'B2', 'VIP-3'
    LoaiGhe VARCHAR(20) DEFAULT 'Standard', -- 'Standard', 'VIP', 'Couple'
    GiaPhuTroi DECIMAL(10, 2) DEFAULT 0,
    FOREIGN KEY (ID_PhongChieu) REFERENCES PHONGCHIEU(ID)
);

-- Bảng 7: DATVE (Lưu trữ đơn hàng/giao dịch)
CREATE TABLE DATVE (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    ID_KhachHang INT, -- NULL nếu là khách vãng lai
    NgayDat DATETIME DEFAULT CURRENT_TIMESTAMP,
    TongTien DECIMAL(10, 2) NOT NULL,
    TinhTrangThanhToan VARCHAR(20) NOT NULL, -- 'Pending', 'Paid', 'Cancelled'
    FOREIGN KEY (ID_KhachHang) REFERENCES KHACHHANG(ID)
);

-- Bảng 8: VE (Chi tiết từng chiếc vé trong đơn hàng)
CREATE TABLE VE (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    ID_DatVe INT NOT NULL,
    ID_SuatChieu INT NOT NULL,
    ID_Ghe INT NOT NULL,
    MaVeQR VARCHAR(100) NOT NULL UNIQUE, -- Mã QR duy nhất cho mỗi vé
    GiaBan DECIMAL(10, 2) NOT NULL,
    TinhTrangVe VARCHAR(20) DEFAULT 'Active', -- 'Active', 'Used', 'Cancelled'
    FOREIGN KEY (ID_DatVe) REFERENCES DATVE(ID),
    FOREIGN KEY (ID_SuatChieu) REFERENCES SUATCHIEU(ID),
    FOREIGN KEY (ID_Ghe) REFERENCES GHE(ID),
    -- Đảm bảo mỗi ghế chỉ được đặt 1 lần trong 1 suất chiếu
    UNIQUE (ID_SuatChieu, ID_Ghe)
);

-- Bảng 9: KHUYENMAI
CREATE TABLE KHUYENMAI (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    MaKhuyenMai VARCHAR(50) UNIQUE NOT NULL,
    MoTa VARCHAR(255),
    PhanTramGiam INT, -- Giảm theo phần trăm (0-100)
    GiaTriGiam DECIMAL(10, 2), -- Giảm theo số tiền
    NgayBatDau DATE,
    NgayKetThuc DATE
);
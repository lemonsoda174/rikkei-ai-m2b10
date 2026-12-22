"""Soạn tin nhắn báo giá gửi khách."""
from abc_tour.du_lieu import TOUR
from abc_tour.tien import hien_thi
from abc_tour.tinh_gia import tinh_gia


def bao_gia(ma_tour, nguoi_lon, tre_em=0):
    tong = tinh_gia(ma_tour, nguoi_lon, tre_em)
    return (f"Tour {TOUR[ma_tour]['ten']}, {nguoi_lon} người lớn, "
            f"{tre_em} trẻ em: {hien_thi(tong)}")

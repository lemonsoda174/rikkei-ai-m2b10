"""Tính giá một đơn đặt tour."""
from abc_tour.du_lieu import TOUR
from abc_tour.loi import LoiDonHang
from abc_tour.tien import lam_tron

TI_LE_TRE_EM = 0.7


def tinh_gia(ma_tour, nguoi_lon, tre_em=0):
    """Tổng tiền của đơn, đơn vị nghìn đồng."""
    if ma_tour not in TOUR:
        raise LoiDonHang(f"Không có tour {ma_tour}")
    if nguoi_lon < 1:
        raise LoiDonHang("Cần ít nhất 1 người lớn")
    if nguoi_lon + tre_em > TOUR[ma_tour]["con_cho"]:
        raise LoiDonHang("Không đủ chỗ")
    gia = TOUR[ma_tour]["gia"]
    return lam_tron(gia * nguoi_lon + gia * TI_LE_TRE_EM * tre_em)

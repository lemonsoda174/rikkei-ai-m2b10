"""Tính giá một đơn đặt tour."""
from abc_tour.du_lieu import MA_GIAM, TOUR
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


def ap_ma_giam(tong_tien, ma, ngay):
    """Số tiền còn phải trả sau khi áp mã giảm giá, đơn vị nghìn đồng.

    ngay là chuỗi dạng "2026-07-01". Mã không có hoặc đã hết hạn thì
    raise LoiDonHang.
    """
    if ma not in MA_GIAM:
        raise LoiDonHang(f"Không có mã giảm giá {ma}")
    thong_tin = MA_GIAM[ma]
    if ngay > thong_tin["het_han"]:
        raise LoiDonHang(f"Mã {ma} đã hết hạn")
    giam = min(tong_tien * thong_tin["phan_tram"] / 100, thong_tin["toi_da"])
    return lam_tron(tong_tien - giam)

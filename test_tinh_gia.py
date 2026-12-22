import pytest
from abc_tour.bao_gia import bao_gia
from abc_tour.loi import LoiDonHang
from abc_tour.tinh_gia import tinh_gia


def test_nguoi_lon():
    assert tinh_gia("HL01", 2) == 5000


def test_co_tre_em():
    assert tinh_gia("SP02", 2, 1) == 8880


def test_het_cho():
    with pytest.raises(LoiDonHang):
        tinh_gia("SP02", 6)


def test_bao_gia():
    assert bao_gia("HL01", 2) == "Tour Hạ Long 2 ngày, 2 người lớn, 0 trẻ em: 5.000.000đ"

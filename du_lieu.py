"""Dữ liệu tour và mã giảm giá."""

TOUR = {
    "HL01": {"ten": "Hạ Long 2 ngày", "gia": 2500, "con_cho": 12},
    "SP02": {"ten": "Sa Pa 3 ngày", "gia": 3290, "con_cho": 5},
    "PQ03": {"ten": "Phú Quốc 4 ngày", "gia": 6990, "con_cho": 20},
}

# phan_tram: % giảm, toi_da: số tiền giảm tối đa, het_han: ngày cuối còn dùng được
MA_GIAM = {
    "HE2026": {"phan_tram": 10, "toi_da": 500, "het_han": "2026-08-31"},
    "TET2027": {"phan_tram": 15, "toi_da": 1000, "het_han": "2027-02-10"},
}

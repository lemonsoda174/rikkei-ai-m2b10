"""Xử lý tiền. Đơn vị: nghìn đồng, số nguyên."""


def lam_tron(so_tien):
    """Làm tròn đến 10 nghìn đồng gần nhất."""
    return int(so_tien / 10 + 0.5) * 10


def hien_thi(so_tien):
    """2500 -> '2.500.000đ'"""
    return f"{so_tien * 1000:,}đ".replace(",", ".")

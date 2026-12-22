"""Gửi báo giá qua email."""
import os
import smtplib


def gui(nguoi_nhan, noi_dung):
    may_chu = smtplib.SMTP_SSL("smtp.abctravel.example", 465)
    may_chu.login("baogia@abctravel.example", os.environ["MAT_KHAU_EMAIL"])
    may_chu.sendmail("baogia@abctravel.example", nguoi_nhan, noi_dung.encode())
    may_chu.quit()

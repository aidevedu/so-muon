"""Bước kiểm người giao việc viết sẵn. Chạy: python3 kiem.py"""
import subprocess
import sys
from datetime import date

from so_muon import tien_phat

P = {"ma": "P", "nguoi": "An", "sach": "A", "ngay_muon": date(2026, 12, 1), "ngay_tra": None}
loi = 0
for ngay, dung in [(15, 0), (18, 0), (19, 2000), (25, 14000)]:
    ra = tien_phat(P, date(2026, 12, ngay))
    dat = ra == dung
    loi += not dat
    print("ĐẠT " if dat else "TRƯỢT", f"mượn 01/12, tính tới {ngay}/12: ra {ra}, cần {dung}")
loi += subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"]).returncode != 0
sys.exit(1 if loi else 0)

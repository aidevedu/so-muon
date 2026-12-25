"""Đọc phiếu mượn và tính số ngày trễ."""

import csv
from datetime import date

HAN_MUON = 14


def doc_phieu(duong_dan):
    """Đọc file CSV, trả về list các dict; ngay_tra là None khi chưa trả."""
    with open(duong_dan, encoding="utf-8", newline="") as f:
        ds = list(csv.DictReader(f))
    for phieu in ds:
        phieu["ngay_muon"] = date.fromisoformat(phieu["ngay_muon"])
        tra = phieu["ngay_tra"]
        phieu["ngay_tra"] = date.fromisoformat(tra) if tra else None
    return ds


def so_ngay_tre(phieu, hom_nay):
    """Số ngày trễ so với hạn; phiếu đã trả thì tính tới ngày trả."""
    den = phieu["ngay_tra"] or hom_nay
    return max(0, (den - phieu["ngay_muon"]).days - HAN_MUON)


MIEN_PHAT = 3
PHAT_MOI_NGAY = 2000
TRAN_PHAT = 50000


def tien_phat(phieu, hom_nay):
    """Tiền phạt theo điều 3 và 4 của QUY-DINH.md, số nguyên đồng."""
    tre = so_ngay_tre(phieu, hom_nay)
    return min(TRAN_PHAT, max(0, tre - MIEN_PHAT) * PHAT_MOI_NGAY)

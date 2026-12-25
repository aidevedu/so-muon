"""In báo cáo mượn sách của một ngày."""

import sys
from datetime import date

from so_muon import doc_phieu, so_ngay_tre, tien_phat


def phieu_qua_han(ds, hom_nay):
    """Các phiếu quá hạn tính tới hom_nay."""
    return [p for p in ds if so_ngay_tre(p, hom_nay) > 0]


def bao_cao(ds, hom_nay):
    """Trả về báo cáo dạng chuỗi nhiều dòng."""
    qua_han = phieu_qua_han(ds, hom_nay)
    dong = [f"Ngày {hom_nay.isoformat()}", f"Quá hạn: {len(qua_han)} phiếu"]
    for p in qua_han:
        dong.append(f"{p['ma']} {p['nguoi']}: trễ {so_ngay_tre(p, hom_nay)} ngày, phạt {tien_phat(p, hom_nay)} đ")
    return "\n".join(dong)


if __name__ == "__main__":
    ngay = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    print(bao_cao(doc_phieu("data/phieu.csv"), ngay))

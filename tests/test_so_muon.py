import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from so_muon import so_ngay_tre


def phieu(muon, tra=None):
    return {"ma": "P", "nguoi": "An", "sach": "A", "ngay_muon": muon, "ngay_tra": tra}


class TestSoNgayTre(unittest.TestCase):
    def test_dung_han(self):
        self.assertEqual(so_ngay_tre(phieu(date(2026, 12, 1)), date(2026, 12, 15)), 0)

    def test_tre_mot_ngay(self):
        self.assertEqual(so_ngay_tre(phieu(date(2026, 12, 1)), date(2026, 12, 16)), 1)


if __name__ == "__main__":
    unittest.main()

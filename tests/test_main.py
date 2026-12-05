import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from main import tinh_diem_tb, xep_loai


def run_tests():
    # Kiem tra ham tinh_diem_tb
    assert tinh_diem_tb(8.0, 7.0) == 7.5, "Sai phep tinh diem trung binh 1"
    assert tinh_diem_tb(9.0, 9.5) == 9.25, "Sai phep tinh diem trung binh 2"

    # Kiem tra ham xep_loai
    assert xep_loai(8.5) == "Gioi", "Sai xep loai Gioi"
    assert xep_loai(7.0) == "Kha", "Sai xep loai Kha"
    assert xep_loai(5.5) == "Trung binh", "Sai xep loai Trung binh"
    assert xep_loai(4.0) == "Yeu", "Sai xep loai Yeu"

    print("Tat ca cac test deu PASS!")


if __name__ == "__main__":
    run_tests()

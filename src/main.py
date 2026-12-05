import csv


def tinh_diem_tb(diem1, diem2):
    return (diem1 + diem2) / 2


def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"


def main():
    danh_sach = []

    # Doc file CSV
    with open("data/sinhvien.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for dong in reader:
            ma = dong["ma_sv"]
            ten = dong["ho_ten"]
            diem1 = float(dong["diem_python"])
            diem2 = float(dong["diem_cSDL"])

            diem_tb = tinh_diem_tb(diem1, diem2)
            loai = xep_loai(diem_tb)

            sinh_vien = [ma, ten, diem_tb, loai]
            danh_sach.append(sinh_vien)

    # Hien thi danh sach ra man hinh
    print("=== DANH SACH SINH VIEN ===")
    for sv in danh_sach:
        print(f"{sv[0]} - {sv[1]} - Diem TB: {round(sv[2], 2)} - Xep loai: {sv[3]}")

    # Tim sinh vien co diem cao nhat
    diem_cao_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv[2] > diem_cao_nhat[2]:
            diem_cao_nhat = sv

    print("\n=== SINH VIEN CO DIEM CAO NHAT ===")
    print(f"{diem_cao_nhat[0]} - {diem_cao_nhat[1]} - Diem TB: {round(diem_cao_nhat[2], 2)} ({diem_cao_nhat[3]})")

    # Ghi ket qua vao tep result/ketqua.txt (Cau 3)
    with open("result/ketqua.txt", "w", encoding="utf-8") as out:
        out.write("=== DANH SACH SINH VIEN ===\n")
        for sv in danh_sach:
            out.write(f"{sv[0]} - {sv[1]} - Diem TB: {round(sv[2], 2)} - Xep loai: {sv[3]}\n")

        out.write("\n=== SINH VIEN CO DIEM CAO NHAT ===\n")
        out.write(f"{diem_cao_nhat[0]} - {diem_cao_nhat[1]} - Diem TB: {round(diem_cao_nhat[2], 2)} ({diem_cao_nhat[3]})\n")


if __name__ == "__main__":
    main()

import pandas as pd
import numpy as np

# Đọc dữ liệu từ file Excel
df = pd.read_excel("DiemHK1.xlsx")

# Hàm xếp loại theo điểm trung bình
def xep_loai(diem):
    if diem >= 8.5: return "A"
    elif diem >= 7.0: return "B"
    elif diem >= 5.5: return "C"
    elif diem >= 4.0: return "D"
    else: return "F"

while True:
    print("\n===== MENU =====")
    print("1. Bài 1: Đọc dữ liệu & xem thông tin tổng quát")
    print("2. Bài 2: Tính điểm trung bình học phần")
    print("3. Bài 3: Xếp loại sinh viên theo điểm TB")
    print("4. Bài 4: Thống kê mô tả điểm TB")
    print("5. Bài 5: Thống kê tần suất dữ liệu")
    print("6. Bài 6: GroupBy theo lớp")
    print("7. Bài 7: GroupBy theo giới tính")
    print("8. Bài 8: Tổng hợp nhiều chỉ tiêu bằng agg")
    print("9. Bài 9: GroupBy nhiều điều kiện (Lớp + Giới tính)")
    print("10. Bài 10: Pivot Table theo lớp & xếp loại")
    print("11. Bài 11: Crosstab theo lớp & giới tính")
    print("12. Bài 12: Phân nhóm điểm học lực")
    print("13. Bài 13: Xếp hạng sinh viên trong từng lớp")
    print("14. Bài 14: Tìm SV có điểm cao nhất từng lớp")
    print("0. Thoát")
    
    choice = input("Chọn bài muốn chạy: ")
    
    if choice == "0":
        break
    
    elif choice == "1":
        # Bài 1
        print("5 dòng đầu:\n", df.head())
        print("5 dòng cuối:\n", df.tail())
        print("Thông tin cấu trúc:\n")
        print(df.info())
        print("Thống kê mô tả:\n", df.describe())
    
    elif choice == "2":
        # Bài 2
        df["DiemTB"] = 0.2*df["Điểm QT"] + 0.3*df["Điểm GK"] + 0.5*df["Điểm CK"]
        print(df[["Mã SV","Họ và tên","DiemTB"]].head())
    
    elif choice == "3":
        # Bài 3
        df["XepLoai"] = df["DiemTB"].apply(xep_loai)
        print(df[["Họ và tên","DiemTB","XepLoai"]].head())
    
    elif choice == "4":
        # Bài 4
        print("Trung bình:", df["DiemTB"].mean())
        print("Lớn nhất:", df["DiemTB"].max())
        print("Nhỏ nhất:", df["DiemTB"].min())
        print("Độ lệch chuẩn:", df["DiemTB"].std())
    
    elif choice == "5":
        # Bài 5
        print("Thống kê theo lớp:\n", df["Lớp"].value_counts())
        print("Thống kê theo xếp loại:\n", df["XepLoai"].value_counts())
        print("Thống kê theo giới tính:\n", df["Giới tính"].value_counts())
        print("Thống kê theo chuyên ngành (nếu có):\n", df.get("Chuyên ngành","Không có"))
    
    elif choice == "6":
        # Bài 6
        print(df.groupby("Lớp")["DiemTB"].mean())
    
    elif choice == "7":
        # Bài 7
        print(df.groupby("Giới tính")["DiemTB"].mean())
    
    elif choice == "8":
        # Bài 8
        print(df.groupby("Lớp")["DiemTB"].agg(["count","mean","max","min"]))
    
    elif choice == "9":
        # Bài 9
        print(df.groupby(["Lớp","Giới tính"])["DiemTB"].agg(["count","mean"]))
    
    elif choice == "10":
        # Bài 10
        pivot1 = pd.pivot_table(df, index="Lớp", columns="XepLoai",
                                values="Mã SV", aggfunc="count", fill_value=0)
        print(pivot1)
    
    elif choice == "11":
        # Bài 11
        print(pd.crosstab(df["Lớp"], df["Giới tính"]))
    
    elif choice == "12":
        # Bài 12
        bins = [0,5,7,8.5,10]
        labels = ["<5","5-6.9","7-8.4",">=8.5"]
        df["NhomDiem"] = pd.cut(df["DiemTB"], bins=bins, labels=labels, right=False)
        print(pd.crosstab(df["Lớp"], df["NhomDiem"]))
    
    elif choice == "13":
        # Bài 13
        df["XepHangTrongLop"] = df.groupby("Lớp")["DiemTB"].rank(ascending=False, method="dense")
        print(df[["Họ và tên","Lớp","DiemTB","XepHangTrongLop"]].sort_values(["Lớp","XepHangTrongLop"]))
    
    elif choice == "14":
        # Bài 14
        idx = df.groupby("Lớp")["DiemTB"].idxmax()
        sv_max = df.loc[idx, ["Họ và tên","Lớp","DiemTB"]]
        print(sv_max)
    
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")

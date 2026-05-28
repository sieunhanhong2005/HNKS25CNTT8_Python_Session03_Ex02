# he thogn van chay vi dev ko thuc hien lenh chan o phan if 
for i in range(3):
    print(f"Xu li nhan vien thu: {i + 1}")
    working_days = int(input("Nhap so ngay cong trong thang: "))
    if working_days == 0:
        print("Canh bao: nhan vien nghi ca thang, ko xet duyet thuong")
    else:
        bonus_amout = working_days * 200000
        print(f"Nhan vien {i + 1} nhan duoc {bonus_amout} tien thuong")
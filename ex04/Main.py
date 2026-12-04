from QuanLySinhVien import QuanLySinhVien

qlsv = QuanLySinhVien()
while (1 == 1):
    print("\nCHUONG TRINH QUAN LY SINH VIEN")
    print("1. Them sinh vien")
    print("2. Cap nhat thong tin sinh vien")
    print("3. Xoa sinh vien boi ID")
    print("4. Tim kiem sinh vien theo ten")
    print("5. Sap xep sinh vien theo diem trung binh")
    print("6. Sap xep sinh vien theo ten chuyen nganh")
    print("7. Hien thi danh sach sinh vien")
    print("0. Thoat")

    key = int(input("Nhap tuy chon: "))
    if (key == 1):
        print("\nThem sinh vien:")
        qlsv.nhapSinhVien()
        print("\nThem thanh cong!")
    elif (key == 2):
        if(qlsv.soLuongSinhVien() > 0):
            print("\nCap nhat thong tin sinh vien:")
            print("\nNhap ID: ")
            ID = int(input())
            qlsv.updateSinhVien(ID)
        else:
            print("Danh sach sinh vien trong!")
    elif (key == 3):
        if(qlsv.soLuongSinh() > 0):
            print("\nXoa sinh vien:")
            print("\nNhap ID: ")
            ID = int(input())
            if (qlsv.deleteById(ID)):
                print("\nSinh vien co id ", ID, "da duoc xoa!")
            else:
                print("Khong tim thay sinh vien co id", ID)
        else:
            print("Danh sach sinh vien trong!")
    elif (key == 4):
        if(qlsv.soLuongSinh() > 0):
            print("Tim kiem sinh vien theo ten.")
            print("Nhap ten: ")
            name = input()
            searchResult = qlsv.findByName(name)
            qlsv.showSinhVien(searchResult) 
        else:
            print("Danh sach sinh vien trong!")
    elif (key == 5):
        if (qlsv.soLuongSinhVien() > 0):
            print("\nSap xep danh sach sinh vien theo diem TB giam dan.")
            qlsv.sortByDiemTB()
            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("Danh sach sinh vien trong!")
    elif (key == 6):
        if (qlsv.soLuongSinhVien() > 0):
            print("\nSap xep sinh vien theo ten.")
            qlsv.sortByName()
            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("Danh sach sinh vien trong!")
    elif (key == 7):
        if (qlsv.soLuongSinhVien() > 0):
            print("Hien thi danh sach sinh vien.")
            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("Danh sach sinh vien trong!")
    elif (key == 0):
        print("\nKhong co chuc nang nay!")
        print("\nHay chon chuc nang trong hop menu.")
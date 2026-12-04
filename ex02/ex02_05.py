soGioLam = float(input("Nhap so gio lam: "))
luongGio = float(input("Nhap thu lao tren moi gio lam tieu chuan: "))
gioTieuChuan = 44
gioVuotChuan = max(0, soGioLam - gioTieuChuan)

thucLinh = gioTieuChuan * luongGio + gioVuotChuan * luongGio * 1.5

print(f"Luong thuc linh la: {thucLinh}")
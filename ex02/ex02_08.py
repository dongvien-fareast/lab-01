def chia_het_cho_5 (soNhiPhan):
    soThapPhan = int(soNhiPhan, 2)
    if soThapPhan % 5 == 0:
        return True
    else:
        return False

chuoiSoNhiPhan = input("Nhap chuoi nhi phan (phan tach boi dau phay): ")

soNhiPhanList = chuoiSoNhiPhan.split(',')
soChiaHetCho5 = [so for so in soNhiPhanList if chia_het_cho_5(so)]

if len(soChiaHetCho5) > 0:
    ketQua = ','.join(soChiaHetCho5)
    print("So nhi phan co gia tri chia het cho 5: ", ketQua)
else:
    print("Khong co so nhi phan co gia tri chia het cho 5 trong chuoi da nhap.")
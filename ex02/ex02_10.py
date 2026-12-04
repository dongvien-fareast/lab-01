def dao_nguoc_chuoi(chuoi):
    return chuoi[::-1]

inputString = input("Nhap chuoi: ")

print("Chuoi dao nguoc: ", dao_nguoc_chuoi(inputString))
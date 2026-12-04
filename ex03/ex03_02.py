def dao_nguoc_chuoi(chuoi):
    return chuoi[::-1]

inputList = input("Nhap danh sach cac so, cach nhau bang dau phay: ")
numbers = list(map(int, inputList.split(',')))

list_dao_nguoc = dao_nguoc_chuoi(numbers)
print("Danh sach dao nguoc: ", list_dao_nguoc)
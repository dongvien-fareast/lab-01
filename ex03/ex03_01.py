def tinh_tong_so_chan(list):
    tong = 0
    for so in list:
        if so % 2 == 0:
            tong += so
    return tong

inputList = input("Nhap danh sach cac so, cach nhau bang dau phay: ")
numbers = list(map(int, inputList.split(',')))

tong_chan = tinh_tong_so_chan(numbers)
print("Tong cua cac so chan trong danh la: ", tong_chan)
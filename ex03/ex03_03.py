def tao_tuple_tu_list(lst):
    return tuple(lst)

inputList = input("Nhap danh sach cac so, cach nhau bang dau phay: ")
numbers = list(map(int, inputList.split(',')))

my_tuple = tao_tuple_tu_list(numbers)
print("List: ", numbers)
print("Tuple: ", my_tuple)
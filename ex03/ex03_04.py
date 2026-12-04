def truy_cap_phan_tu(tupleData):
    firstElement = tupleData[0]
    lastElement = tupleData[-1]
    
    return (firstElement, lastElement)

input_tuple = eval(input("Nhap tuple, vi du (1, 2, 3): "))
first, last = truy_cap_phan_tu(input_tuple)

print(f"Phan tu dau tien: {first}")
print(f"Phan tu cuoi cung: {last}")
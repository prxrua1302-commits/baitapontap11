import math

lst = []

n = int(input("Nhập số phần tử: "))
for i in range(n):
    lst.append(int(input()))

print("Danh sách:", lst)


k = int(input("Nhập k: "))
print("Số lần xuất hiện:", lst.count(k))

def is_prime(x):
    if x < 2:
        return False
    for i in range(2, int(math.sqrt(x)) + 1):
        if x % i == 0:
            return False
    return True

tong = sum(x for x in lst if is_prime(x))
print("Tổng số nguyên tố:", tong)


lst.sort()
print("Sau khi sắp xếp:", lst)


lst.clear()
print("Sau khi xóa:", lst)
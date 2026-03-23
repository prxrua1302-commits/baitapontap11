arr = []

for i in range(5):
    s = input(f"Nhập chuỗi {i+1}: ")
    arr.append(s)
def binary_search(arr, x):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            left = mid + 1
        else:
            right = mid - 1

    return -1

x = input("Nhập chuỗi cần tìm: ")
pos = binary_search(arr, x)

if pos != -1:
    print("Tìm thấy tại vị trí:", pos)
else:
    print("Không tìm thấy")
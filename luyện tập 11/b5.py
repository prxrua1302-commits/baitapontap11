d = {"a": 1, "b": 2, "c": 3}

key = input("Nhập key: ")

if key in d:
    print("Tồn tại, value =", d[key])
else:
    print("Không tồn tại")
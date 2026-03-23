d = {}

n = int(input("Nhập số người: "))
for i in range(n):
    name = input("Tên: ")
    age = int(input("Tuổi: "))
    d[name] = age

avg = sum(d.values()) / len(d)
print("Tuổi trung bình:", avg)
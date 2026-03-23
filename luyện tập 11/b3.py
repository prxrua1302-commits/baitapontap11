nums = list(map(int, input("Nhập dãy số: ").split()))

tong = 0
print("Số chẵn:")

for n in nums:
    if n % 2 == 0:
        print(n, end=" ")
        tong += n

print("\nTổng =", tong)
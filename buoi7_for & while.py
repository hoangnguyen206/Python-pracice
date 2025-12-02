# range(start, stop, step): sinh ra dãy số và duyệt trên dãy số dó

a = range(1, 10, 1)

for i in range(50):
    print(i, end = " ")
else:
    print()
    print("vong lap ket thuc")

n = 1234
dem = 0
while n != 0:
    dem += 1
    n //= 10
print(dem)

# list có thể lưu nhiều kiểu dữ liệu khác nhau
# constructor list(): tạo được trên các iterable, có thể duyệt được (không nhận số)
# độ dài dùng hàm len()
# có negative index (-1 từ phải sang trái)
a = [1,2,3,4,5]
for i in range(len(a)):
    print(a[i], end = ' ')

for i in a:
    print(i, end = ' ')
# mảng 1000 phần tử 0
a = [0] * 1000

# muốn copy
b = a.copy() # hoặc b = a[:]
# append : coi x là phần tử và thêm vào cuối (dù x là list -> list lồng nhau)
# insert : thêm vào vị trí bất kì
# extend : lấy các phần tử trong x rồi thêm vào list

# pop(index) : xoá tại chỉ số và trả về giá trị được xoá
# remove(value): xoá giá trị đầu tiên trong mảng = value

# in : check có mặt
# count : trả về số lần xuất hiện của 1 phần tử
# index : trả về index đầu tiền của giá trị
# reverse : lật ngược list // hoặc b = a[::-1]

# list.sort() : sắp xếp trực tiếp trên list gốc, hàm trả về None ( a list.sort() = None)
# sorted(list): tạo bản copy đã sắp xếp
# list.sort(reverse = True) : đảo ngược
# sorted(list, reverse = True)

# matrix = [[0,0]] * 3, sẽ tạo mảng mảng con bên trong, nhưng nó cùng tham chiếu 1 mảng gốc

# list slicing: a[1 : 4 : 1] (start : stop : end)


#nhập mảng
a = list(map(int, input().split()))

a = [int(i) for i in input().split()]



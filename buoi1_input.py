'''
# cu phap : input(prompt)
# ham tra ve xau ki tu o kieu str, can ep kieu cho bien phu hop
s = input('xin nhap :')
print(type(s))
print('xau vua nhap la :', s)
#muon nhap kieu du lieu khac, can ep kieu
a = int(input("xin nhap "))
print(a, type(a))

'''
#xử lý trường hợp nhập nhiều dữ liệu cho nhiều biến trên 1 dòng
s = input('nhap 3 so: ')
a = s.split() # a bây giờ là mảng các xâu
# split(sep, maxsplit) với sep là kí tự tách (mặc định khoảng trắng, maxsplit là số lần tách)

print(a)
x, y, z = map(int, a) # ánh xạ từ a vào x, y, z với kiểu int
print(x, y, z)
# viết gộp
m, n, p, q = map(int, input('nhap 4 so: ').split())
print(m + n + q + p)




# print(obj, separator, end)
# obj : doi tuong
# sep : phan cách giữa các đối tượng khi in ( mặc định là dấu cách)
# end : kí tự kết thúc tại cuối dòng (mặc định là enter)
a = 100
b = 200
c = 300
print(a, b, c)
print('hoang', "ck")
# trong py không có char, chỉ có string, dùng nháy đơn, kép đều được
print(a,b,c, sep = "", end = "!\n")
# neu can chu thich tren nhieu dong, ta dùng 3 nháy kép """

"""
this is a comment
"""
#BIEN
#so thực, sô nguyên, và số phức. muốn in kiểu dữ liệu ta dùng ham type()
# ten bien phan biet hoa thuong, khong co ki tu dac biet, khong bat dau bang so
#py khong gioi han về giá trị số nguyên, có thể xử lý số nguyên lớn
# cac bien có thể lưu dưới dạng cơ số khác nhau \\\ 0b hoặc 0B là hệ 2, 0o hoặc 0O là hệ 8, 0x hoặc 0X là hệ 16.
#  trước biến cần có kiểu cơ số


a = 5
b = 5.0
c = 5 + 3j
d = 0b010101
print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))

#in số thực
x = 10.1213234
print('%.2f' % x) # in 2 số sau dấu phẩy
print('{:.2f}'.format(x))
name = "Hoang"
score = 9.456

# Dùng format() với nhiều giá trị:
print("Name: {}, Score: {:.2f}".format(name, score))
# ➜ Name: Hoang, Score: 9.46

y = 3 + 5j
print(y.real)
print(y.imag)

#kieu bool : True và False (viết hoa đầu chữ)
a = True
print(a)
a = -1
print(bool(a))
# xau
#luu tren nhieu dong bang 3 dau nhay don
c = '''Nguyen
Huy
Hoang'''
print(c, type(c))
#co the ep string sang int, float va ngược lại
d = '3441241.5'
x = int(float(d))
print(x)
print(float(d))
#het video 4

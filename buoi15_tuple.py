# tuple are immutable
#tuple có thể chứa tất cả kiểu object
#tuple truy cập bằng chỉ số, có chỉ số âm


s = 'hoang'
x = tuple(s)
print(x)
a = (1,2,3)
c = (a,) # nếu có 1 phần tử phải có ,
print(c)
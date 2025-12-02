# map(function, itearble) trả về object map
# apply function cho mọi phần tử trong iterable
def nhan(x):
    return x * 2
a = [1, 2, 3]
x = map(nhan, a)
x = map(lambda x : x + 2, a)
print(list(x))

#filter(function, iterable) : trả về object filter
# lọc các phần tử trong iterable theo function (function trả về True/False)
y = filter(lambda x : x % 2 == 0, a)
print(list(y))

# kết hợp
nums = [1, 2, 3, 4, 5, 6]
result = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, nums)))
print(result)

# có thể dùng cho nhiều iterable
a = [1, 2]
b = [3, 4]
c = list(map(lambda x, y: x + y, a, b))
print(c)

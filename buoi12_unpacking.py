a = [1,2,3]
b, c, d = a
x, *y = a # *y là list các phần tử còn lại
# có thể x, *y, z để tách đầu, cuối
a = [1, 2]
b = [3, 4]
c = [*a, *b] # chỗ này sẽ mở list a, b chứ không phải list lồng list



print(x)
print(y)

def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
print(add(*nums))

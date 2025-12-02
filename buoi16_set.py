# set : không có thứ tự, không có phần tử trùng, có thể thay đổi
# set không chứa mutable
s = {1,2,3}
ss = set() # phai dung set() vi {} la dict
s.add(10)
s.remove(10)  # lỗi nếu không có
s.discard(10) # không lỗi nếu không có

len(s)
s.clear()
s.update([3,4,5])   # thêm nhiều phần tử

s = {x*x for x in range(5)}  # {0,1,4,9,16}

a = {1,2,3,4,5}
b = {2,4,6,8}

x = a | b # hợp (a.union(b))
y = a & b # giao a.intersection(b)
z = a - b # hieu a.difference(b)
k = a ^ b # thuộc A hoặc thuộc B nhưng không thuộc cả hai (a.symmetric_difference(b))
m = a.issubset(b) # a có nằm hoàn toàn tron b
n = a.issuperset(b) # a có chứa hoàn toàn b
q = a.isdisjoint(b)




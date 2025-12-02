
# dictionary: giong map trong c++/java
# key : unique va immutable

# Cách 1
d = {"a": 1, "b": 2}

# Cách 2
d = dict(a=1, b=2)

# Cách 3 từ list/tuple
d = dict([("a", 1), ("b", 2)])

#truy cập
print(d["a"])    # 1
d["c"] = 3       # thêm mới key-value
d["a"] = 10      # cập nhật value

#tránh lỗi truy cập
print(d.get("z", 0))  # key, default_value

d.pop("a")          # xóa key "a" và trả value
d.pop("z", None)    # xóa key "z" nếu có, không lỗi nếu không
del d["b"]          # xóa key "b"
d.clear()           # xóa tất cả

# duyệt
for key in d:            # duyệt key
    print(key, d[key])

for key, value in d.items():   # duyệt key + value
    print(key, value)

for value in d.values():  # chỉ duyệt value
    print(value)

# comprehension
squares = {x: x*x for x in range(5)}
print(squares)  # {0:0, 1:1, 2:4, 3:9, 4:16}

#nested
students = {
    "Alice": {"age": 20, "grade": 9},
    "Bob": {"age": 21, "grade": 8}
}
print(students["Alice"]["grade"])  # 9


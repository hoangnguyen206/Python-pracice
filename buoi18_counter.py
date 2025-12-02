from collections import Counter
# most_common(k): k phan tu xuat hien nhieu nhat
# elements : lap lai tung phan tu theo so luong xuat hien cua no

c1 = Counter("aabbc")
c2 = Counter("abbdd")

c1.update(["a", "a", "c"])
c2.subtract(["a", "b"])
b1 = list(c1.items())
print(b1)
print(c1 + c2)     # cộng số lượng (âm thành 0)
print(c1 - c2)     # trừ, không âm
print(c1 & c2)     # giao: lấy min
print(c1 | c2)     # hợp: lấy max

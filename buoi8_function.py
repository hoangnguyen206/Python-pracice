# sử dụng từ khoá def
# hàm không có lệnh return sẽ trả về giá trị None
def tong(a, b):
    return a + b
a = 1
b = 2

# phân tách hàm main

if __name__ == "__main__":
    a = 3
    b = 4
    print(tong(a, b))
# keyword arguments : truyền tham số theo tên
    print(tong(b=10, a=20))

# default arguments : tham số mặc định
def tinhtong(a, b=5):
    return a + b
    print(tinhtong(10))
    print(tinhtong(10, 20))
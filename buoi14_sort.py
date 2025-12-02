from functools import cmp_to_key
# sort(key = ..., reverse = ...)
from functools import cmp_to_key

a = [1,2,5,4]

words = ['apple', 'banana', 'kiwi', 'cherry']
words.sort(key=len)  # sắp xếp theo độ dài
print(words)          # ['kiwi', 'apple', 'banana', 'cherry']

# theo chữ cái đảo ngược
words.sort(key=lambda x: x[0])  # theo chữ cái đầu tiên
# Theo grade, nếu trùng grade thì theo tên
# students.sort(key=lambda x: (x[1], x[0])) so sánh theo thứ tự trong tuple

def complex_key(student):
    name, grade = student
    # ví dụ: ưu tiên học sinh có tên ngắn hơn, nếu trùng thì grade cao hơn
    return (len(name), -grade)

# students.sort(key=complex_key)
# print(students)

def cmp(a, b):
    name_a, grade_a = a
    name_b, grade_b = b

    # ưu tiên tên ngắn
    if len(name_a) != len(name_b):
        return -1 if len(name_a) < len(name_b) else 1

    # nếu tên bằng nhau → điểm cao lên trước
    if grade_a != grade_b:
        return -1 if grade_a > grade_b else 1

    return 0

a = [5,3,2,1]
a.sort(key = cmp_to_key(cmp))


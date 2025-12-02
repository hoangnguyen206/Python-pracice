# _ protected
# __ private

"""có nạp chồng toán tử (
    __add__(self, other) : +
    __sub__(self, other): -
    __mul__(self, other): *
    __truediv__(self, other): /
    __floordiv__(self, other): //
    __mod__(self, other): %
    __and__(self, other): &
    __xor__(self, other): ^
    __or__(self, other): |
    __lshift__(self, other): <<
    __rshift__(self, other): >>
    __eq__(self, other): ==
    __ne__(self, other): !=
    __lt__(self, other): <
    __le__(self, other): <=
    __gt__(self, other): >
    __ge__(self, other): >=
    """
# muốn tạo abstract class/interface: phải import ABC (module base)

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass  # đây là abstract method

class Dog(Animal):
    def make_sound(self):
        print("Woof")  # phải implement nếu muốn khởi tạo Dog


class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f'{self.name} {self.age} years old'

class student(person):
    def __init__(self, name, age, msv):
        super().__init__(name, age)
        self.msv = msv
    def __str__(self):
        return f'{self.name} {self.msv} years old'


if __name__ == '__main__':
        s = person('John', 36)
        print(s)
        b = student('John', 36, 24021487)
        print(b)



#Django Trainee Assignment
'1.An instance of the Rectangle class requires length:int and width:int to be initialized.'
class Rectangle():
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

# Creating an instance:
rect = Rectangle(10, 5)  
print(rect.length)
print(rect.width)

'2.We can iterate over an instance of the Rectangle class '
class Rectangle():
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        return iter((self.length, self.width))
    
rect = Rectangle(10, 5)

for value in rect:  
    print(value)

'3.When an instance of the Rectangle class is iterated over, we first get its length in the format: {length: <VALUE_OF_LENGTH>} followed by the width {width: <VALUE_OF_WIDTH>}'
class Rectangle():
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        return iter([
            {'length': self.length},
            {'width': self.width}
        ])


rect = Rectangle(10, 5)

for item in rect:
    print(item)



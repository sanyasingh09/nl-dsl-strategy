class BinaryOp:
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

class Field:
    def __init__(self, name):
        self.name = name

class Indicator:
    def __init__(self, name, field, period):
        self.name = name
        self.field = field
        self.period = period

class Number:
    def __init__(self, value):
        self.value = value

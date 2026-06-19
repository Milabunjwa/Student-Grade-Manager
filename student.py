class Student:

    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def __str__(self):
        return f"{self.name}: {self.mark}"
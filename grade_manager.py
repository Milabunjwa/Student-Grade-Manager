from student import Student


class GradeManager:

    def __init__(self):
        self.students = []

    def add_student(self, name, mark):
        student = Student(name, mark)
        self.students.append(student)

    def get_average(self):
        if not self.students:
            return 0

        total = sum(student.mark for student in self.students)
        return total / len(self.students)

    def get_highest_mark(self):
        if not self.students:
            return None

        return max(self.students, key=lambda student: student.mark)

    def get_lowest_mark(self):
        if not self.students:
            return None

        return min(self.students, key=lambda student: student.mark)

    def get_students(self):
        return self.students
    
        
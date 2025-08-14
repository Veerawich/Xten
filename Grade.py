class Grade:
    def __init__(self, grade):
        self.grade = grade.upper()
    def grades(self):
        if self.grade in 'A':
            return 3
        elif self.grade in'B':
            return 2.5
        elif self.grade in 'C':
            return 2
        elif self.grade in 'D':
            return 1.5
        else:
            return 0


from Grade import *
from Exp import *

class Salary:
    def __init__(self, name, salary):
        self.name = name.lower()
        self.salary = salary
    def bonus(self, g, e):
        result = self.salary
        for i in g:
            grad = i['name'].split()[0].lower()
            if self.name == grad:
                grad = Grade(i['grade'])
                result *= Grade.grades(grad)
                break
        for j in e:
            experience = j['name'].lower()
            if self.name == experience:
                exp = Exp(j['exp'])
                result *= Exp.m2y(exp)
                break
        return result
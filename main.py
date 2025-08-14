from Salary import *
from Grade import *
from Exp import *

querySalary = [
    {'name': 'James', 'salary': 25000},
    {'name': 'John', 'salary': 15000},
    {'name': 'Mark', 'salary': 40000},
    {'name': 'Emma', 'salary': 38000},
    {'name': 'Max', 'salary': 27000},
    {'name': 'Scott', 'salary': 32000}
]

queryExp = [
{'name': 'emma', 'exp': 55},
{'name': 'max', 'exp': 32},
{'name': 'james', 'exp': 63},
{'name': 'john', 'exp': 9},
{'name': 'mark', 'exp': 49},
{'name': 'scott', 'exp': 74}
]

queryGrade = [
{'name': 'James Wilson', 'grade': 'D'},
{'name': 'John Gatlin', 'grade': 'B'},
{'name': 'Scott Madison', 'grade': 'A'},
{'name': 'Mark Gray', 'grade': 'C'},
{'name': 'Max Raven', 'grade': 'B'},
{'name': 'Emma Ford', 'grade': 'B'},
]

result = []

for i in querySalary:
    sal = Salary(i['name'], i['salary'])
    b = Salary.bonus(sal, queryGrade, queryExp)
    result.append({'name': i['name'].lower(), 'bonus': b})


print(result)

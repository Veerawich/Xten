class Exp:
    def __init__(self, exp):
        self.exp = exp
    def m2y(self):
        year = self.exp/12
        if year < 1:
            return 1.5
        elif year < 3:
            return 2
        elif year < 5:
            return 2.5
        else:
            return 3
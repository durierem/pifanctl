class Profile:
    def __init__(self, delay, fun):
        self.delay = delay
        self.fun = fun

    def __call__(self, temp):
        return self.fun(temp)


class Default(Profile):
    def __init__(self):
        super().__init__(1, lambda x: x / 100)

class Medium(Profile):
    def __init__(self):
        super().__init__(5, self.__curve)

    def __curve(self, x):
        if x < 60: return 0.0
        if x >= 60 and x < 70: return 0.25
        if x >= 70 and x < 75: return 0.5
        if x >= 75 and x < 80: return 0.75
        if x >= 80: return 1.0

class Silent(Profile):
    def __init__(self):
        super().__init__(5, self.__curve)

    def __curve(self, x):
        if x < 65: return 0.0
        if x >= 65 and x < 70: return 0.25
        if x >= 70 and x < 80: return 0.5
        if x >= 80: return 1.0

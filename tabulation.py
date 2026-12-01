import math

class Tabulation:

    def calculate_function(self, x):
        if x <= 2.3:
            return (2 * x + 1) / (x + 2)
        else:
            return math.sqrt(x + 1) + 0.7 * math.cos(x)

    def calculate_steps(self, start, end, step):
        return round((end - start) / step) + 1

    def create_x_values(self, start, end, step):
        n = self.calculate_steps(start, end, step)
        x = []

        for i in range(n):
            x.append(round(start + i * step, 10))

        return x

    def calculate_y_values(self, x):
        y = []

        for value in x:
            y.append(self.calculate_function(value))

        return y

    def find_max_index(self, y):
        return y.index(max(y))

    def find_min_index(self, y):
        return y.index(min(y))

    def calculate_sum(self, y):
        return sum(y)
    
    def calculate_average(self, y):
     return sum(y) / len(y)
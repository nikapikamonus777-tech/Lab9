
class Printer:

    @staticmethod
    def print_table(x_values, y_values):
        print(f"{'№':>5} {'x':>12} {'y':>15}")

        for i, (x, y) in enumerate(zip(x_values, y_values)):
            print(f"{i:5d} {x:12.4f} {y:15.6f}")

    @staticmethod
    def print_extreme(name, index, x_values, y_values):
        print(name)
        print(f"Номер элемента: {index}")
        print(f"x = {x_values[index]:.6f}")
        print(f"y = {y_values[index]:.6f}")

    @staticmethod
    def print_statistics(total, average):
        print(f"Сума значень: {total:.6f}")
        print(f"Середнє арифметичне: {average:.6f}")

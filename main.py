
from tabulation import Tabulation
from printer import Printer


def main():

    tabulation = Tabulation()

    start = 0
    end = 2.5
    step = 0.005

    x_values = tabulation.create_x_values(start, end, step)

    y_values = tabulation.calculate_y_values(x_values)

    Printer.print_table(x_values, y_values)

    max_index = tabulation.find_max_index(y_values)
    min_index = tabulation.find_min_index(y_values)

    print()

    Printer.print_extreme(
        "Максимальне значення:",
        max_index,
        x_values,
        y_values
    )

    print()

    Printer.print_extreme(
        "Мінімальне значення:",
        min_index,
        x_values,
        y_values
    )

    print()

    total = tabulation.calculate_sum(y_values)
    average = tabulation.calculate_average(y_values)

    Printer.print_statistics(total, average)


if __name__ == "__main__":
    main()

import random
import scipy.integrate as spi


def is_below(x, y):
    # To be considered part of integral sum, point must be below the curve defined by f(x)
    return y <= f(x)

def monte_carlo_simulation(a, b, num_points):
    points = [(random.uniform(a, b), random.uniform(0, max(f(a), f(b)))) for _ in range(num_points)]

    below_points = [point for point in points if is_below(point[0], point[1])]

    M = len(below_points)
    N = len(points)
    area_rectangle = (b - a) * (f(b) - 0)
    integral_value = (M / N) * area_rectangle

    return integral_value

# Визначте функцію, яку потрібно інтегрувати
def f(x):
    return 3*(x**2) + 7*x + 11

if __name__ == '__main__':
    # Визначте межі інтегрування
    a = 1  # нижня межа
    b = 3  # верхня межа

    result, error = spi.quad(f, a, b)

    # Кількість експериментів
    num_points = [15_000, 150_000, 1_500_000]

    # Виконання симуляції
    for num in num_points:
        integral_value = monte_carlo_simulation(a, b, num)
        print(f"Analytical value of integral (quad): {result}")
        print(f"Monte-Carlo value of the integral with {num} of points: {integral_value}")

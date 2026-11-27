import math


def area(r):
    '''
    Вычисление площади круга через радиус.

    Вход:
        r (float) — радиус круга
    Выход:
        float — площадь круга
    Пример вызова:
        python

        from circle import area
        result = area(5)
        print(result)  # 78.53981633974483
    '''
    return math.pi * r * r


def perimeter(r):
    '''
    Вычисление длины окружности через радиус.

    Вход:
        r (float) — радиус круга
    Выход:
        float — длина окружности
    Пример вызова:
        python

        from circle import perimeter
        result = perimeter(5)
        print(result)  # 31.41592653589793
    '''
    return 2 * math.pi * r

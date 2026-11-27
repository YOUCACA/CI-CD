def area(a, h):
    '''
    Вычисление площади треугольника через основание и высоту.

    Вход:
        a (float) — длина основания
        h (float) — высота, проведённая к основанию
    Выход:
        float — площадь треугольника
    Пример вызова:
        python

        from triangle import area
        result = area(3, 5)
        print(result)  # 7.5
    '''
    return a * h / 2


def perimeter(a, b, c):
    '''
    Вычисление периметра треугольника через три стороны.

    Вход:
        a (float) — первая сторона
        b (float) — вторая сторона
        c (float) — третья сторона
    Выход:
        float — периметр треугольника
    Пример вызова:
        python

        from triangle import perimeter
        result = perimeter(3, 4, 5)
        print(result)  # 12
    '''
    return a + b + c

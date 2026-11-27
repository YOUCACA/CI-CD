def area(a):
    '''
    Вычисление площади квадрата через сторону.

    Вход:
        a (float) — сторона квадрата
    Выход:
        float — площадь квадрата
    Пример вызова:
        python

        from square import area
        result = area(5)
        print(result)  # 25
    '''
    return a * a


def perimeter(a):
    '''
    Вычисление периметра квадрата через сторону.

    Вход:
        a (float) — сторона квадрата
    Выход:
        float — периметр квадрата
    Пример вызова:
        python

        from square import perimeter
        result = perimeter(5)
        print(result)  # 20
    '''
    return 4 * a

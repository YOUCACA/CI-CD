import math


def area(r): 
    ''' 
    Вычисление площади круга через радиус. 
    
    Вход: 
	r (float) - радиус круга  
    Выход:
	float - площадь круга
    '''

    return math.pi * r * r



def perimeter(r): 
	'''
    Вычисление периметра окружности через радиус.

    Вход: 
	r(float) - радиус круга

    Выход: 
	float - длина окружности

	'''

    return 2 * math.pi * r



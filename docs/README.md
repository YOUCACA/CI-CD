# Geometric Lib - Библиотека геометрических вычислений

## Общее описание решения

Geometric Lib — это библиотека на Python для вычисления площадей и периметров геометрических фигур. 
Библиотека включает модули для работы с кругом, квадратом и треугольником.

Каждый модуль содержит функции для вычисления:
- Площади фигуры
- Периметра фигуры

## Описание функций

### Модуль circle.py

#### `area(r)`
Вычисляет площадь круга по радиусу.

**Вход:**
- `r` (float): радиус круга

**Выход:**
- float: площадь круга

**Пример вызова:**
```python
from circle import area
result = area(5)
print(result)  # 78.5
```
#### 'perimeter(r)'
Вычисляет длину окружности по радиусу.

**Вход:**
- 'r' (float): радиус круга

**Выход:**
- float: длина окружности

**Пример вызова:**
```python
from circle import perimeter
result = perimeter(5)
print(result)  # 31.4
```
### Модуль square.py

#### `area(a)`
Вычисляет площадь квадрата по стороне.

**Параметры:**
- `a` (float): сторона квадрата 

**Возвращаемое значение:**
- float: площадь квадрата

**Пример вызова:**
```python
from square import area
result = area(5)
print(result)  # 25
```

#### 'perimeter(a)'
Вычисляет периметр квадрата.

**Вход:**
- `a` (float): сторона квадрата

**Выход:**
- float: периметр квадрата

**Пример вызова:**
``` python
from square import perimeter
result = perimeter(5)
print(result) # 20
```

### Модуль triangle.py

#### 'area(a)'
Вычисляет площадь треугольника через высоту и сторону.

**Вход:**
- `h` (float): высота треугольника
- `a` (float): сторона треугольника, к которой проведена высота

**Выход:**
- float: площадь треугольника 

**Пример вызова**
``` python
from triangle import area
result = area(2,4)
print(result) # 4
```

#### 'perimeter(a, b, c)'
Вычисляет периметр треугольника по трем сторонам.

**Вход:**
- `a` (float): первая сторона
- `b` (float): вторая сторона
- `c` (float): третья сторона

**Выход:**
- float: периметр треугольника

**Пример вызова:**
```python
from triangle import perimeter
result = perimeter(1,2,3)
print(result) # 3
```

## История изменений проекта

```markdown
## 3. История изменений проекта

Ниже приведена история коммитов основного репозитория (самый последний коммит не включен в список согласно требованиям):

| Хэш коммита | Сообщение коммита |
| :--- | :--- |
| `86edb1c` | (origin/release) L-05: Update Docs. Add user agreement info |
| `438b89a` | L-05: Add user agreement |
| `6adb962` | L-03: Docs added |
| `3049431` | (origin/feature) L-04: Add rectangle.py |
| `b5b0fae` | (origin/develop) L-04: Update docs for calculate.py |
| `d76db2a` | L-04: Add calculate.py |
| `51c40eb` | L-04: Doc updated for triangle |
| `d080c78` | L-04: Triangle added |
| `d078c8d` | (HEAD -> lab2_documentation, origin/main, origin/HEAD, main) L-03: Docs added |
| `8ba9aeb` | L-03: Circle and square added |
```

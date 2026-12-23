import random


def get_numbers_ticket(min, max, quantity):
    """
    Генерує унікальні випадкові числа в заданому діапазоні.

    Args:
        min (int): Мінімальне можливе число (не менше 1).
        max (int): Максимальне можливе число (не більше 1000).
        quantity (int): Кількість чисел для генерації.

    Returns:
        list: Відсортований список унікальних випадкових чисел.
        Якщо параметри некоректні, повертає порожній список.
    """
    if type(min) != int or type(max) != int or type(quantity) != int:
        return []
    
    if min < 1 or max > 1000 or  min > max:
        return []
    
    if quantity < 1 or quantity > (max - min + 1):
        return []
    
    if quantity < min:
        return []

    numbers = set()

    while len(numbers) < quantity:
        number = random.randint(min, max)
        numbers.add(number)

    return sorted(numbers)  
print(get_numbers_ticket(1, 49, 6)) 
"""Небольшие расчёты для учёта товаров."""


def items_per_box(items: int, boxes: int) -> float:
    """Рассчитать среднее число товаров в одной коробке.

    @param items: Количество товаров, целое неотрицательное число.
    @param boxes: Количество коробок, целое положительное число.
    @return: Среднее число товаров на коробку.
    @raise ValueError: Товаров меньше нуля или коробок меньше одной.
    """
    if items < 0 or boxes <= 0:
        raise ValueError("Нужны товары от 0 и хотя бы одна коробка.")
    return items / boxes


def boxes_needed(items: int, capacity: int) -> int:
    """Вычислить минимальное количество коробок для упаковки.

    @param items: Количество товаров, целое неотрицательное число.
    @param capacity: Вместимость коробки, целое положительное число.
    @return: Количество коробок с округлением вверх.
    @raise ValueError: Товаров меньше нуля или вместимость меньше единицы.
    """
    if items < 0 or capacity <= 0:
        raise ValueError("Нужны товары от 0 и вместимость больше 0.")
    return (items + capacity - 1) // capacity


def remaining_stock(stock: int, shipped: int) -> int:
    """Вычислить остаток товара после отгрузки.

    @param stock: Количество товаров на складе, целое от нуля.
    @param shipped: Количество отгруженных товаров, целое от нуля.
    @return: Остаток товаров на складе.
    @raise ValueError: Значение отрицательное или отгрузка больше остатка.
    """
    if stock < 0 or not 0 <= shipped <= stock:
        raise ValueError("Отгрузка должна быть в пределах остатка.")
    return stock - shipped

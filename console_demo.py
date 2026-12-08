from inventory import boxes_needed


def show_boxes_needed(items: int, capacity: int) -> None:
    print(f"Нужно коробок: {boxes_needed(items, capacity)}")

from schemas import Item, ItemCreate

ITEMS = [
    Item(id=1, name="notebook", price=12.5),
    Item(id=2, name="pen", price=1.75),
]


def get_item(item_id: int):
    if item_id > len(ITEMS):
        return None
    return ITEMS[item_id]


def add_item(payload: ItemCreate) -> Item:
    """Create a new item and append it to memory."""
    next_id = len(ITEMS) + 1
    item = Item(id=next_id, name=payload.name, price=payload.price)
    ITEMS.append(item)
    return item


def average_price(items: list[Item]) -> float:
    total = sum(item.price for item in items)
    return total / len(items)

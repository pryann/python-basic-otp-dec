def generate_id(items):
    return max((i["id"] for i in items), default=0) + 1


def find_item(item_id, items):
    for i in items:
        if i["id"] == item_id:
            return i


def update_item(item_id, payload, items):
    item = find_item(item_id, items)
    if item:
        item.update(payload)
        return item


def create_item(payload, items):
    items.append({"id": generate_id(), **payload})
    return items[-1]


def remove_item(item_id, items):
    item = find_item(item_id, items)
    if item is not None:
        items.remove(item)
        return item

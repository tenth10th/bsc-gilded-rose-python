from typing import List

from item import Item

BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
AGED_BRIE = "Aged Brie"
SULFURAS = "Sulfuras, Hand of Ragnaros"
CONJURED = "Conjured Mana Cake"


class GildedRose(object):
    def __init__(self, items: List[Item]):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name == SULFURAS:
                continue

            item.sell_in -= 1

            if has_normal_quality(item):
                rate = -2 if item.sell_in < 0 else -1
            elif item.name == BACKSTAGE_PASSES:
                rate = update_backstage_passes(item)
            elif item.name == AGED_BRIE:
                rate = 2 if item.sell_in < 0 else 1

            item.quality += rate
            item.quality = max(item.quality, 0)
            item.quality = min(item.quality, 50)

def has_normal_quality(item: Item):
    return item.name not in (AGED_BRIE, BACKSTAGE_PASSES)

def update_backstage_passes(item: Item) -> int:
    rate = 1
    if item.sell_in < 10:
        rate += 1
    if item.sell_in < 5:
        rate += 1
    if item.sell_in < 0:
        rate = item.quality * -1
    return rate

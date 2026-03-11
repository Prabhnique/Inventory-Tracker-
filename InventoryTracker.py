class InventoryTracker:
    def __init__(self):
        self.items = {}

    def add_item(self, item_name, quantity):
        self.items[item_name] = quantity

    def checkStockLevel(self, item_name):
        if item_name in self.items:
            return self.items[item_name]
        return "Item not found"
    
def alertLowStock(self, item_name):
        if item_name in self.items:
            if self.items[item_name] < 5:
                return f"Low stock alert for {item_name}"
            return f"Stock level is sufficient for {item_name}"
        return "Item not found"
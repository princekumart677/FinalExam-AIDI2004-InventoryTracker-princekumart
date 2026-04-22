# Final Exam AIDI 2004 - princekumart

class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        self.inventory[name] = quantity

    def updateStock(self, item_name, new_quantity):
        """Updates the stock quantity of an existing item in the inventory."""
        self.inventory[item_name] = new_quantity
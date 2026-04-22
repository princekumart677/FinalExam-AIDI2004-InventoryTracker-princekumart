# Final Exam AIDI 2004 - [Your Name]

class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        self.inventory[name] = quantity
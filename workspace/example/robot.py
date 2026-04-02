# robot.py
# This file contains our Class definition.

class SpaceRobot:
    def __init__(self, name):
        self.name = name
        self.battery = 100
        self.inventory = []       # A list to store collected items
        self.is_active = True     # A boolean variable controlling the robot's life
    
    def explore(self):
        # Using conditional statements (if/else) to check internal state
        if self.battery >= 20:
            print(f"[{self.name}] Exploring the sector...")
            self.battery = self.battery - 20
        else:
            print(f"[{self.name}] WARNING: Battery too low to explore!")
            self.is_active = False

    def recharge(self):
        """Recharges the robot's battery back to maximum."""
        # TODO: Set battery to initial value
        
        # TODO: Print a message saying "[Robot Name] is fully recharged!"
        pass # Remove this 'pass' when you write your code
    
    def collect(self, item_name):
        # Modifying a list using .append()
        self.inventory.append(item_name)
        print(f"[{self.name}] Collected a new item: {item_name}")

    def show_status(self):
        print(f"\n--- {self.name} Status ---")
        print(f"Battery: {self.battery}%")
        print(f"Inventory: {self.inventory}")
        print("-----------------------\n")
# operations.py
# This file contains helper functions. It acts as our "toolkit".

def boot_sequence(system_name):
    """Prints a cool boot-up sequence using a for loop and a list."""
    print(f"--- Booting {system_name} ---")
    
    # Using a list
    systems = ["Power", "Navigation", "Sensors", "Life Support"]
    
    # Using a for loop
    for sys in systems:
        print(f"Checking {sys}... OK!")
    
    print("--- Boot Complete ---\n")

def evaluate_inventory(inventory_list, values_dict):
    """Calculates the total value of items using a list and a dictionary."""
    total_value = 0
    
    for item in inventory_list:
        # We use .get() to safely check the dictionary. 
        # If an item is unknown, it defaults to a value of 0.
        item_value = values_dict.get(item, 0)
        total_value = total_value + item_value
    
    return total_value


def count_rare_items(inventory_list, target_item):
    """Counts how many times a specific item appears in the inventory."""
    count = 0
    # TODO: Write a 'for' loop to go through each 'item' in the inventory_list
    
        # TODO: Inside the loop, write an 'if' statement. 
        # If the item is equal to the target_item, add 1 to 'count'
        
    return count
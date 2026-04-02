# main.py
# This is the entry point of our program. It brings everything together.

# Importing our custom code from the other files
from robot import SpaceRobot
import operations

def main():
    # Using a function from operations.py
    operations.boot_sequence("Mars Rover OS")

    # Creating an Object from our Class
    my_rover = SpaceRobot("Curiosity-X")
    
    # A dictionary to store the score value of different items
    item_database = {
        "Rock": 10,
        "Crystal": 50,
        "Alien Artifact": 500
    }

    print("Welcome to the Space Explorer Terminal!")
    
    # The Main Application Loop (while loop)
    # This loop keeps running as long as the robot is active
    while my_rover.is_active:
        my_rover.show_status()
        
        print("Commands: [1] Explore  [2] Collect Crystal  [3] Collect Rock  [4] Recharge  [5] Quit")
        choice = input("Enter command number: ")
        
        # Handling User Input with if/elif/else
        if choice == "1":
            my_rover.explore()
        elif choice == "2":
            my_rover.collect("Crystal")
        elif choice == "3":
            my_rover.collect("Rock")
        elif choice == "4":
            # TODO: Call the recharge() method on your robot object
            pass # once completed you have to remove the 'pass'
        elif choice == "5":
            print("Initiating manual shutdown sequence...")
            break  # The 'break' keyword forces the while loop to exit immediately
        else:
            print("Invalid command. Please try again.")
    
    # Final calculation after the loop ends
    print("\nMission Ended. Calculating score...")
    
    # Passing the robot's list and our dictionary to the helper function
    final_score = operations.evaluate_inventory(my_rover.inventory, item_database)
    
    print(f"Final Mission Score: {final_score} points!")
        
    # TODO: Call the new count_rare_items() function inside operations.py. 
    # Pass the proper arguments to the function.
    # Save the result in a variable called 'total_crystals'
    
    # TODO: Print "You collected [total_crystals] rare crystals!"

    print("Goodbye!")

# This tells Python to run the main() function only when we execute THIS specific script
if __name__ == "__main__":
    main()
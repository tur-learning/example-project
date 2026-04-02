# main.py
from player import Player
import trivia_api

def main():
    print("=====================================")
    print("   🌐 THE GLOBAL PYTHON TRIVIA 🌐   ")
    print("=====================================\n")
    
    # Setup the Player
    user_name = input("Enter your name, challenger: ")
    p1 = Player(user_name)
    
    # Fetch Questions (Let's get 5 questions for this round)
    questions = trivia_api.get_questions(5)
    
    if not questions:
        print("No questions loaded. Exiting game.")
        return # Stop the program if the download failed

    print("\nGet ready... The game is starting!\n")
    
    # Game Loop
    for q_data in questions:
        # Check if the player died
        if not p1.is_alive():
            break
            
        print("-" * 40)
        print(f"❤️ Lives: {p1.lives}   |   🏆 Score: {p1.score}")
        print("-" * 40)
        
        # Print the question
        print("❓ " + q_data["question"])
        
        # Print the options dynamically
        for index, option in enumerate(q_data["options"]):
            # enumerate gives us an index starting from 0, so we add 1 for the user
            print(f"  [{index + 1}] {option}")
            
        # Get user input
        print("")
        choice = input("Your answer (1-4): ")
        
        # Validate the input
        if choice in ["1", "2", "3", "4"]:
            choice_index = int(choice) - 1 # Convert back to 0-based index
            selected_answer = q_data["options"][choice_index]
            
            if selected_answer == q_data["correct"]:
                p1.correct_answer()
            else:
                print(f"Incorrect. The right answer was: {q_data['correct']}")
                p1.wrong_answer()
        else:
            print("Invalid input! You lose a life for typing gibberish.")
            p1.wrong_answer()
            
        print("\nPress Enter to continue...")
        input() # Pause before the next question

    # Game Over Screen
    print("=====================================")
    print("             GAME OVER               ")
    print("=====================================")
    print(f"Final Score for {p1.name}: {p1.score} points.")

if __name__ == "__main__":
    main()
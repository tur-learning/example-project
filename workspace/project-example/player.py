# player.py

class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.lives = 3

    def correct_answer(self):
        self.score += 10
        print(f"✅ Correct! +10 points. Current score: {self.score}")

    def wrong_answer(self):
        self.lives -= 1
        print(f"❌ Wrong! You lost a life. Lives left: {self.lives}")

    def is_alive(self):
        # Returns True if lives are greater than 0, else False
        return self.lives > 0
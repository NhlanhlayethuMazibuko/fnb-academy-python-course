# The High-Score Tracker Game

# Infinite loop
while True:

    # Score
    score = input("Enter your game score").strip().lower()

    # User wants to stop?
    if score == "stop":
        print("Game session ended!")
        break

    # Convert score to an integer    
    score = int(score)

    # Check if it's a high score
    if score > 100:
        print("Wow! That's a new high score!")
    else:
        print("Good try, keep playing!")
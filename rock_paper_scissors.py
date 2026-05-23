import random
import time

def determine_winner(user, computer):
    """Core mathematical engine to check game rules."""
    if user == computer:
        return "tie"
    if (user == "rock" and computer == "scissors") or \
       (user == "scissors" and computer == "paper") or \
       (user == "paper" and computer == "rock"):
        return "user"
    return "computer"

def dramatic_countdown():
    """Simulates real-life suspense before showing choices."""
    print("\n✊ ROCK...")
    time.sleep(0.4)
    print("✋ PAPER...")
    time.sleep(0.4)
    print("✌️ SCISSORS...")
    time.sleep(0.4)
    print("💥 SHOOT!!!\n" + "─" * 30)

def main():
    # Global tracking variables
    total_wins = 0
    total_losses = 0
    total_ties = 0
    current_streak = 0
    max_streak = 0
    round_number = 1
    
    valid_choices = ["rock", "paper", "scissors"]

    print("=" * 60)
    print("    🎮 WELCOME TO THE CODSUB ULTIMATE RPS CHAMPIONSHIP    ")
    print("=" * 60)
    
    # Mode selection menu
    print("Select Game Mode:")
    print(" [1] Best of 3 Match (First to 2 wins)")
    print(" [2] Best of 5 Match (First to 3 wins)")
    print(" [3] Endless Arcade Mode")
    print("=" * 60)
    
    while True:
        mode = input("👉 Enter choice (1/2/3): ").strip()
        if mode in ['1', '2', '3']:
            break
        print("❌ Invalid mode choice. Please select 1, 2, or 3.")

    target_wins = 2 if mode == '1' else (3 if mode == '2' else float('inf'))
    
    # Main Gameplay Loop
    while True:
        print(f"\n⚡ ROUND {round_number} ⚡")
        print(f"📊 Score Dashboard -> 🧑 You: {total_wins} | 🤖 AI: {total_losses} | 🤝 Ties: {total_ties}")
        print(f"🔥 Current Win Streak: {current_streak} (Max: {max_streak})")
        print("─" * 60)

        # 1. User Input Handling
        user_choice = input("👉 Make your move (Rock/Paper/Scissors) or type 'exit': ").strip().lower()
        
        if user_choice == 'exit':
            break
            
        if user_choice not in valid_choices:
            print("❌ Choice unrecognized! Enter 'rock', 'paper', or 'scissors'.")
            continue

        # 2. Computer Strategy Generation
        computer_choice = random.choice(valid_choices)

        # 3. Trigger Dramatic Arcade Pause
        dramatic_countdown()

        print(f"🧑 Your Move     :  {user_choice.upper()}")
        print(f"🤖 AI Move       :  {computer_choice.upper()}")
        print("─" * 30)

        # 4. Process Logic Matchup
        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("🤝 RESULT: A perfectly matched tie!")
            total_ties += 1
            current_streak = 0 
        elif result == "user":
            print("🎉 RESULT: Outstanding! You score a point!")
            total_wins += 1
            current_streak += 1
            if current_streak > max_streak:
                max_streak = current_streak
        else:
            print("💥 RESULT: Ouch! The AI outsmarted you!")
            total_losses += 1
            current_streak = 0

        print("=" * 60)
        time.sleep(1.0) # Pause so player can read the round summary

        # 5. Check Tournament Victory Conditions
        if total_wins == target_wins:
            print("\n👑🏆 TOURNAMENT GRAND CHAMPION! YOU WIN THE MATCH! 🏆👑")
            break
        elif total_losses == target_wins:
            print("\n💀 DEFEAT! The computer has won the tournament bracket. 💀")
            break

        round_number += 1

    # --- FINAL ADVANCED SUMMARY REPORT ---
    total_games = total_wins + total_losses + total_ties
    win_percentage = (total_wins / total_games) * 100 if total_games > 0 else 0

    print("\n" + "█" * 60)
    print("               📊 FINAL CAREER METRICS                ")
    print("█" * 60)
    print(f"🔹 Matches Logged  : {total_games}")
    print(f"🔹 Victories       : {total_wins}")
    print(f"🔹 Defeats         : {total_losses}")
    print(f"🔹 Draws           : {total_ties}")
    print(f"🔹 Highest Streak  : {max_streak} Rounds Row")
    print(f"🔹 Win Efficiency  : {win_percentage:.1f}%")
    print("█" * 60 + "\n")

if __name__ == "__main__":
    main()
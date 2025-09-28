import random
import os
import time

# Create symbols (pairs)
symbols = list("A B C D E F G H".split()) * 2
random.shuffle(symbols)

# Create 4x4 board
board = [symbols[i:i+4] for i in range(0, len(symbols), 4)]
revealed = [[False]*4 for _ in range(4)]

def print_board():
    os.system('cls' if os.name == 'nt' else 'clear')  # Clear screen
    print("   0 1 2 3")
    for i, row in enumerate(board):
        row_display = []
        for j, card in enumerate(row):
            if revealed[i][j]:
                row_display.append(card)
            else:
                row_display.append("*")
        print(f"{i}  {' '.join(row_display)}")

def get_choice():
    while True:
        try:
            x, y = map(int, input("Enter row and column (e.g., 1 2): ").split())
            if 0 <= x < 4 and 0 <= y < 4 and not revealed[x][y]:
                return x, y
            else:
                print("Invalid choice, try again.")
        except:
            print("Please enter two numbers separated by space.")

def main():
    pairs_found = 0
    moves = 0
    
    while pairs_found < 8:
        print_board()
        print(f"Moves: {moves}, Pairs Found: {pairs_found}")
        
        # First choice
        x1, y1 = get_choice()
        revealed[x1][y1] = True
        print_board()
        
        # Second choice
        x2, y2 = get_choice()
        revealed[x2][y2] = True
        print_board()
        
        moves += 1
        
        # Check if pair matches
        if board[x1][y1] == board[x2][y2]:
            print("✅ It's a match!")
            pairs_found += 1
        else:
            print("❌ Not a match!")
            time.sleep(2)
            revealed[x1][y1] = False
            revealed[x2][y2] = False

    print_board()
    print(f"🎉 Congratulations! You completed the game in {moves} moves.")

if __name__ == "__main__":
    main()

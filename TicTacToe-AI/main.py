import math

# Create the board
board = [' ' for _ in range(9)]

# Display the board
def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

# Check winner
def check_winner(b):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # Rows
        [0,3,6], [1,4,7], [2,5,8],  # Columns
        [0,4,8], [2,4,6]            # Diagonals
    ]

    for condition in win_conditions:
        a, c, d = condition
        if b[a] == b[c] == b[d] and b[a] != ' ':
            return b[a]

    if ' ' not in b:
        return 'Draw'

    return None

# Minimax algorithm
def minimax(b, is_maximizing):
    result = check_winner(b)

    if result == 'O':
        return 1
    elif result == 'X':
        return -1
    elif result == 'Draw':
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                score = minimax(b, False)
                b[i] = ' '
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                score = minimax(b, True)
                b[i] = ' '
                best_score = min(score, best_score)
        return best_score

# AI move
def ai_move():
    best_score = -math.inf
    move = None

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, False)
            board[i] = ' '

            if score > best_score:
                best_score = score
                move = i

    board[move] = 'O'

# Human move
def player_move():
    while True:
        try:
            position = int(input("Enter your move (1-9): ")) - 1

            if position < 0 or position > 8:
                print("Choose a number between 1 and 9.")
            elif board[position] != ' ':
                print("Cell already occupied.")
            else:
                board[position] = 'X'
                break

        except ValueError:
            print("Please enter a valid number.")

# Game loop
def play():
    print("========== TIC-TAC-TOE AI ==========")
    print("You are X")
    print("Computer is O")
    print()

    print("Board Positions:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")

    while True:

        print_board()

        player_move()

        result = check_winner(board)
        if result:
            print_board()
            break

        print("Computer is thinking...")
        ai_move()

        result = check_winner(board)
        if result:
            print_board()
            break

    if result == 'X':
        print("🎉 Congratulations! You Win!")
    elif result == 'O':
        print("🤖 Computer Wins!")
    else:
        print("🤝 It's a Draw!")

# Run the game
play()
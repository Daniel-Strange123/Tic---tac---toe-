import random
import time

board = [" ", " ", " ", " ", " ",
         " ", " ", " ", " ", " "]


def input_playerletter():
    playerletter = input("Do you want to be X or O: ").upper()
    while not (playerletter== "X" or playerletter == "O"):
        print("Choose between X and O...")
        playerletter = input().upper()
    if playerletter == "X":
        return ["X", "O"]
    else:
        return ["O", "X"]
def starting_player():
    if random.randint(0,1) == 0:
        return 'computer'
    else:
        return 'player'



def gameboard(board):
# "board" is a list of 10 strings representing the board
    print(' ' + board[7] + ' | ' + board[8] 
    + ' | ' +board[9])
    print('-----------')
    print(' ' + board[4] + ' | ' + board[5] + 
    ' | ' +board[6])
    print('-----------')
    print(' ' + board[1] + ' | ' + board[2] + 
    ' | ' +board[3])


def play_again():
    return input("Do you want to play again? ").lower().startswith('y')
    
def make_move(board, letter, move):
    board[int(move)] = letter
    

def duplicate_board(board):
#This is made for the AI to check out it's move before playing as it cannot be carried out on the real board
    return board.copy()

def winner(bo ,le):
#where bo is an acronym of board, when le is an acronym of length
    return ((bo[7] == le and bo[8] == le and bo[9] == le) or # across the top
    (bo[4] == le and bo[5] == le and bo[6] == le) or # across the middle.
    (bo[1] == le and bo[2] == le and bo[3] == le) or # across the bottom
    (bo[7] == le and bo[4] == le and bo[1] == le) or # down the left side
    (bo[8] == le and bo[5] == le and bo[2] == le) or # down the middle
    (bo[9] == le and bo[6] == le and bo[3] == le) or # down the right side
    (bo[7] == le and bo[5] == le and bo[3] == le) or # diagonal
    (bo[9] == le and bo[5] == le and bo[1] == le)) # diagonal

def isSpacefree(board,move):
    return board[int(move)] == ' '

def get_player_move(board):
    move = ' '
    while move not in '1 2 3 4 5 6 7 8 9'.split() or not isSpacefree(board,move):
        print("Make a move. (1-9)") 
        move = input()
        if move not in '1 2 3 4 5 6 7 8 9'.split() or not isSpacefree(board,move):
            print("Invalid move!")
        else:
         return int(move)
 

    
def random_move(board, movelist):
    possible_moves = []
    for m in movelist:
        if isSpacefree(board, m):
            possible_moves.append (int(m))
    if len(possible_moves) != 0:
        return random.choice(possible_moves)
    else:
        return None
    

def get_computer_move(board, computerLetter):
    if computerLetter == 'X':
        playerletter = 'O'
    else:
        playerletter = 'X'

    for i in range(1,10):
        copy = duplicate_board(board)
        if isSpacefree(copy,i):
            make_move(copy, computerLetter, i)
            if winner(copy, computerLetter):
                return i

    for i in range(1,10):
        copy = duplicate_board(board)
        if isSpacefree(copy,i):
            make_move(copy, playerletter, i)
            if winner(copy, playerletter):
                return i
            
#check if any of the corners are free
    move = random_move (board, (1,3,7,9))
    if move != None:
        return move            

#check if the center is free
    move = random_move (board,(5,))
    if move != None:
        return move
    
#check if the side spaces are free
    move = random_move(board,(2,4,6,8))
    if move != None:
       return move

def isBoardfull():
   for i in range(1,10):
       if isSpacefree (board, i):
           return False
   return True
       
       

#Start of the game
print("Hello user, can i get your name?")
name = input("input your name: ")
print(f"Alright {name}, Welcome to the ultimate tictactoe game.....")
print("Use the numbered grid below as a reference when selecting your moves.")
print("Each number corresponds to a position on the actual game board.")
print(' 7 ' + board[7] + ' | 8 ' + board[8] 
+ ' | 9 ' +board[9])
print('---------------')
print(' 4 ' + board[4] + ' | 5 ' + board[5] + 
' | 6 ' +board[6])
print('---------------')
print(' 1 ' + board[1] + ' | 2 ' + board[2] + 
' | 3 ' +board[3])

while True:
    board = [' ']*10

    playerletter, computerLetter = input_playerletter()
    Turn = starting_player()
    print(f"The {Turn} will go first" )
    game_is_in_progress = True

    while game_is_in_progress:
        if Turn == 'player':
            gameboard(board)
            move = get_player_move(board)
            make_move(board, playerletter, move)
            if winner(board, playerletter):
                gameboard(board)
                print("Congrats! You have bested me.")
                game_is_in_progress = False
            else:
                if isBoardfull():
                    gameboard(board)
                    print("The game is a tie")
                    game_is_in_progress = False
                else:
                    Turn = 'computer'
        else:
            print("computer is thinking") 
            gameboard(board)
            move = get_computer_move(board,computerLetter)
            print("computer is thinking...")
            time.sleep(2)
            print("DEBUG: Computer move is:", repr(move))
            make_move(board,computerLetter,move )
            if winner(board, computerLetter):
                gameboard(board)
                print("You lost to me puny human! Hahaha!")
                game_is_in_progress = False
            else:
                if isBoardfull():
                   gameboard(board)
                   print("The game is a tie")
                   game_is_in_progress = False
                else:
                    Turn = 'player'
    if not play_again():
        break

               
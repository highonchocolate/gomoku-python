"""Gomoku (Five-in-a-Row)

A simple console implementation of Gomoku.

- Choose board size
- Play human vs human OR vs random computer
- First to connect 5 stones (horizontal/vertical/diagonal) wins
"""

# Libraries to import (if any)
import random

 # Implement code for 3.1 here
'''Prints the Game Menu'''
def game_menu():
    print("\n MAIN MENU \n\n")
    print('1. Start a game')
    print('2. Print the board')
    print('3. Place a Stone')
    print('4. Reset the Game')
    print('5. Exit')

# Test code for 3.1 here [The code in this cell should be commented]

# game_menu()

 # Implement code for 3.2 here
'''Creates and initializes the board dictionary with empty spaces as values'''
def create_board(size):
    board={}
    #letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    for i in range(size): #Nested for loops to get a 2D matrix
        for j in range(size):
            board[(i,j)]=" " #Assigning values to keys (i,j)
    return (board)


# Test code for 3.2 here [The code in this cell should be commented]
# print(create_board(9))
#expected output {(0, 0): ' ', (0, 1): ' ', (0, 2): ' ', (0, 3): ' ', (0, 4): ' ', (0, 5): ' ', (0, 6): ' ', (0, 7): ' ', (0, 8): ' ', (1, 0): ' ', (1, 1): ' ', (1, 2): ' ', (1, 3): ' ', (1, 4): ' ', (1, 5): ' ', (1, 6): ' ', (1, 7): ' ', (1, 8): ' ', (2, 0): ' ', (2, 1): ' ', (2, 2): ' ', (2, 3): ' ', (2, 4): ' ', (2, 5): ' ', (2, 6): ' ', (2, 7): ' ', (2, 8): ' ', (3, 0): ' ', (3, 1): ' ', (3, 2): ' ', (3, 3): ' ', (3, 4): ' ', (3, 5): ' ', (3, 6): ' ', (3, 7): ' ', (3, 8): ' ', (4, 0): ' ', (4, 1): ' ', (4, 2): ' ', (4, 3): ' ', (4, 4): ' ', (4, 5): ' ', (4, 6): ' ', (4, 7): ' ', (4, 8): ' ', (5, 0): ' ', (5, 1): ' ', (5, 2): ' ', (5, 3): ' ', (5, 4): ' ', (5, 5): ' ', (5, 6): ' ', (5, 7): ' ', (5, 8): ' ', (6, 0): ' ', (6, 1): ' ', (6, 2): ' ', (6, 3): ' ', (6, 4): ' ', (6, 5): ' ', (6, 6): ' ', (6, 7): ' ', (6, 8): ' ', (7, 0): ' ', (7, 1): ' ', (7, 2): ' ', (7, 3): ' ', (7, 4): ' ', (7, 5): ' ', (7, 6): ' ', (7, 7): ' ', (7, 8): ' ', (8, 0): ' ', (8, 1): ' ', (8, 2): ' ', (8, 3): ' ', (8, 4): ' ', (8, 5): ' ', (8, 6): ' ', (8, 7): ' ', (8, 8): ' '}

 # Implement code for 3.3 here
'''Checks if the key has been assigned a stone value previouly or if it is empty'''
def is_occupied(board,x,y):
    if board[(x,y)]==' ':
        return False #returns False if space is not occupied.
    else:
        return True




# Test code for 3.3 here [The code in this cell should be commented]
# def create_board(size):
#     board={}
#     #letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
#     for i in range(size):
#         for j in range(size):
#             board[(i,j)]=" "
#     return (board)

# create_board(9)

# def is_occupied(board,x,y):
#     if board[(x,y)]==' ':
#         return False
#     else:
#         return True

# board=create_board(9)
# board[(1,2)]='○'
# board[(2,3)]='●'
# print(is_occupied(board,1,2))
# print(is_occupied(board,2,3))
# print(is_occupied(board,0,0))

#expected output

#True
#True
#False

 # Implement code for 3.4 here
'''Takes board, stone and position as input, checks whether the key from position is occupied and if it is empty, assigns the stone value to the key '''
def place_on_board(board, stone, position):
    letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    #print(position)
    #print(position.split(" "))
    split_1= position.split(" ")# converts user input to indices
    #print(split_1)

    x=int(split_1[0])# stores numerical value of row
    y=int(letters.index(split_1[1])) #stores numerical value of column
    #print('x=',x)
    #print('y=',y)
    if is_occupied(board,x,y)==False: #checks if position is empty
        board[(x,y)]=stone
        return True #returns true if stone placed successfully
    else:
        print('Invalid Position')
        return False # returns false if place is occupied.

# Test code for 3.4 here [The code in this cell should be commented]
# def create_board(size):
#     board={}
#     #letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
#     for i in range(size):
#         for j in range(size):
#             board[(i,j)]=" "
#     return (board)


# def is_occupied(board,x,y):
#     if board[(x,y)]==' ':
#         return False
#     else:
#         return True

# board=create_board(20)
# # board[(1,2)]='○'
# # board[(2,3)]='●'
# # board[(8,8)]='●'
# # board[(0,0)]='●'
# # board[(0,8)]='●'
# # board[(8,0)]='●'
# # board[(0,1)]='●'
# # board[(0,2)]='●'
# # board[(0,3)]='●'
# # board[(0,4)]='●'
# # board[(0,5)]='●'
# # board[(0,6)]='●'
# # board[(0,7)]='●'
# # print(is_occupied(board,1,2))
# # print(is_occupied(board,2,3))
# # print(is_occupied(board,0,0))




# stone='●'
# position='20 c'
# board=create_board(21)
# print(board)
# print(place_on_board(board,stone,position))
# #print(board)

#expected output {(0, 0): ' ', (0, 1): ' ', (0, 2): ' ', (0, 3): ' ', (0, 4): ' ', (0, 5): ' ', (0, 6): ' ', (0, 7): ' ', (0, 8): ' ', (0, 9): ' ', (0, 10): ' ', (0, 11): ' ', (0, 12): ' ', (0, 13): ' ', (0, 14): ' ', (0, 15): ' ', (0, 16): ' ', (0, 17): ' ', (0, 18): ' ', (0, 19): ' ', (0, 20): ' ', (1, 0): ' ', (1, 1): ' ', (1, 2): ' ', (1, 3): ' ', (1, 4): ' ', (1, 5): ' ', (1, 6): ' ', (1, 7): ' ', (1, 8): ' ', (1, 9): ' ', (1, 10): ' ', (1, 11): ' ', (1, 12): ' ', (1, 13): ' ', (1, 14): ' ', (1, 15): ' ', (1, 16): ' ', (1, 17): ' ', (1, 18): ' ', (1, 19): ' ', (1, 20): ' ', (2, 0): ' ', (2, 1): ' ', (2, 2): ' ', (2, 3): ' ', (2, 4): ' ', (2, 5): ' ', (2, 6): ' ', (2, 7): ' ', (2, 8): ' ', (2, 9): ' ', (2, 10): ' ', (2, 11): ' ', (2, 12): ' ', (2, 13): ' ', (2, 14): ' ', (2, 15): ' ', (2, 16): ' ', (2, 17): ' ', (2, 18): ' ', (2, 19): ' ', (2, 20): ' ', (3, 0): ' ', (3, 1): ' ', (3, 2): ' ', (3, 3): ' ', (3, 4): ' ', (3, 5): ' ', (3, 6): ' ', (3, 7): ' ', (3, 8): ' ', (3, 9): ' ', (3, 10): ' ', (3, 11): ' ', (3, 12): ' ', (3, 13): ' ', (3, 14): ' ', (3, 15): ' ', (3, 16): ' ', (3, 17): ' ', (3, 18): ' ', (3, 19): ' ', (3, 20): ' ', (4, 0): ' ', (4, 1): ' ', (4, 2): ' ', (4, 3): ' ', (4, 4): ' ', (4, 5): ' ', (4, 6): ' ', (4, 7): ' ', (4, 8): ' ', (4, 9): ' ', (4, 10): ' ', (4, 11): ' ', (4, 12): ' ', (4, 13): ' ', (4, 14): ' ', (4, 15): ' ', (4, 16): ' ', (4, 17): ' ', (4, 18): ' ', (4, 19): ' ', (4, 20): ' ', (5, 0): ' ', (5, 1): ' ', (5, 2): ' ', (5, 3): ' ', (5, 4): ' ', (5, 5): ' ', (5, 6): ' ', (5, 7): ' ', (5, 8): ' ', (5, 9): ' ', (5, 10): ' ', (5, 11): ' ', (5, 12): ' ', (5, 13): ' ', (5, 14): ' ', (5, 15): ' ', (5, 16): ' ', (5, 17): ' ', (5, 18): ' ', (5, 19): ' ', (5, 20): ' ', (6, 0): ' ', (6, 1): ' ', (6, 2): ' ', (6, 3): ' ', (6, 4): ' ', (6, 5): ' ', (6, 6): ' ', (6, 7): ' ', (6, 8): ' ', (6, 9): ' ', (6, 10): ' ', (6, 11): ' ', (6, 12): ' ', (6, 13): ' ', (6, 14): ' ', (6, 15): ' ', (6, 16): ' ', (6, 17): ' ', (6, 18): ' ', (6, 19): ' ', (6, 20): ' ', (7, 0): ' ', (7, 1): ' ', (7, 2): ' ', (7, 3): ' ', (7, 4): ' ', (7, 5): ' ', (7, 6): ' ', (7, 7): ' ', (7, 8): ' ', (7, 9): ' ', (7, 10): ' ', (7, 11): ' ', (7, 12): ' ', (7, 13): ' ', (7, 14): ' ', (7, 15): ' ', (7, 16): ' ', (7, 17): ' ', (7, 18): ' ', (7, 19): ' ', (7, 20): ' ', (8, 0): ' ', (8, 1): ' ', (8, 2): ' ', (8, 3): ' ', (8, 4): ' ', (8, 5): ' ', (8, 6): ' ', (8, 7): ' ', (8, 8): ' ', (8, 9): ' ', (8, 10): ' ', (8, 11): ' ', (8, 12): ' ', (8, 13): ' ', (8, 14): ' ', (8, 15): ' ', (8, 16): ' ', (8, 17): ' ', (8, 18): ' ', (8, 19): ' ', (8, 20): ' ', (9, 0): ' ', (9, 1): ' ', (9, 2): ' ', (9, 3): ' ', (9, 4): ' ', (9, 5): ' ', (9, 6): ' ', (9, 7): ' ', (9, 8): ' ', (9, 9): ' ', (9, 10): ' ', (9, 11): ' ', (9, 12): ' ', (9, 13): ' ', (9, 14): ' ', (9, 15): ' ', (9, 16): ' ', (9, 17): ' ', (9, 18): ' ', (9, 19): ' ', (9, 20): ' ', (10, 0): ' ', (10, 1): ' ', (10, 2): ' ', (10, 3): ' ', (10, 4): ' ', (10, 5): ' ', (10, 6): ' ', (10, 7): ' ', (10, 8): ' ', (10, 9): ' ', (10, 10): ' ', (10, 11): ' ', (10, 12): ' ', (10, 13): ' ', (10, 14): ' ', (10, 15): ' ', (10, 16): ' ', (10, 17): ' ', (10, 18): ' ', (10, 19): ' ', (10, 20): ' ', (11, 0): ' ', (11, 1): ' ', (11, 2): ' ', (11, 3): ' ', (11, 4): ' ', (11, 5): ' ', (11, 6): ' ', (11, 7): ' ', (11, 8): ' ', (11, 9): ' ', (11, 10): ' ', (11, 11): ' ', (11, 12): ' ', (11, 13): ' ', (11, 14): ' ', (11, 15): ' ', (11, 16): ' ', (11, 17): ' ', (11, 18): ' ', (11, 19): ' ', (11, 20): ' ', (12, 0): ' ', (12, 1): ' ', (12, 2): ' ', (12, 3): ' ', (12, 4): ' ', (12, 5): ' ', (12, 6): ' ', (12, 7): ' ', (12, 8): ' ', (12, 9): ' ', (12, 10): ' ', (12, 11): ' ', (12, 12): ' ', (12, 13): ' ', (12, 14): ' ', (12, 15): ' ', (12, 16): ' ', (12, 17): ' ', (12, 18): ' ', (12, 19): ' ', (12, 20): ' ', (13, 0): ' ', (13, 1): ' ', (13, 2): ' ', (13, 3): ' ', (13, 4): ' ', (13, 5): ' ', (13, 6): ' ', (13, 7): ' ', (13, 8): ' ', (13, 9): ' ', (13, 10): ' ', (13, 11): ' ', (13, 12): ' ', (13, 13): ' ', (13, 14): ' ', (13, 15): ' ', (13, 16): ' ', (13, 17): ' ', (13, 18): ' ', (13, 19): ' ', (13, 20): ' ', (14, 0): ' ', (14, 1): ' ', (14, 2): ' ', (14, 3): ' ', (14, 4): ' ', (14, 5): ' ', (14, 6): ' ', (14, 7): ' ', (14, 8): ' ', (14, 9): ' ', (14, 10): ' ', (14, 11): ' ', (14, 12): ' ', (14, 13): ' ', (14, 14): ' ', (14, 15): ' ', (14, 16): ' ', (14, 17): ' ', (14, 18): ' ', (14, 19): ' ', (14, 20): ' ', (15, 0): ' ', (15, 1): ' ', (15, 2): ' ', (15, 3): ' ', (15, 4): ' ', (15, 5): ' ', (15, 6): ' ', (15, 7): ' ', (15, 8): ' ', (15, 9): ' ', (15, 10): ' ', (15, 11): ' ', (15, 12): ' ', (15, 13): ' ', (15, 14): ' ', (15, 15): ' ', (15, 16): ' ', (15, 17): ' ', (15, 18): ' ', (15, 19): ' ', (15, 20): ' ', (16, 0): ' ', (16, 1): ' ', (16, 2): ' ', (16, 3): ' ', (16, 4): ' ', (16, 5): ' ', (16, 6): ' ', (16, 7): ' ', (16, 8): ' ', (16, 9): ' ', (16, 10): ' ', (16, 11): ' ', (16, 12): ' ', (16, 13): ' ', (16, 14): ' ', (16, 15): ' ', (16, 16): ' ', (16, 17): ' ', (16, 18): ' ', (16, 19): ' ', (16, 20): ' ', (17, 0): ' ', (17, 1): ' ', (17, 2): ' ', (17, 3): ' ', (17, 4): ' ', (17, 5): ' ', (17, 6): ' ', (17, 7): ' ', (17, 8): ' ', (17, 9): ' ', (17, 10): ' ', (17, 11): ' ', (17, 12): ' ', (17, 13): ' ', (17, 14): ' ', (17, 15): ' ', (17, 16): ' ', (17, 17): ' ', (17, 18): ' ', (17, 19): ' ', (17, 20): ' ', (18, 0): ' ', (18, 1): ' ', (18, 2): ' ', (18, 3): ' ', (18, 4): ' ', (18, 5): ' ', (18, 6): ' ', (18, 7): ' ', (18, 8): ' ', (18, 9): ' ', (18, 10): ' ', (18, 11): ' ', (18, 12): ' ', (18, 13): ' ', (18, 14): ' ', (18, 15): ' ', (18, 16): ' ', (18, 17): ' ', (18, 18): ' ', (18, 19): ' ', (18, 20): ' ', (19, 0): ' ', (19, 1): ' ', (19, 2): ' ', (19, 3): ' ', (19, 4): ' ', (19, 5): ' ', (19, 6): ' ', (19, 7): ' ', (19, 8): ' ', (19, 9): ' ', (19, 10): ' ', (19, 11): ' ', (19, 12): ' ', (19, 13): ' ', (19, 14): ' ', (19, 15): ' ', (19, 16): ' ', (19, 17): ' ', (19, 18): ' ', (19, 19): ' ', (19, 20): ' ', (20, 0): ' ', (20, 1): ' ', (20, 2): ' ', (20, 3): ' ', (20, 4): ' ', (20, 5): ' ', (20, 6): ' ', (20, 7): ' ', (20, 8): ' ', (20, 9): ' ', (20, 10): ' ', (20, 11): ' ', (20, 12): ' ', (20, 13): ' ', (20, 14): ' ', (20, 15): ' ', (20, 16): ' ', (20, 17): ' ', (20, 18): ' ', (20, 19): ' ', (20, 20): ' '}
#['20', 'c']
#x= 20
#y= 2
#True


 # Implement code for 3.5 here
'''Prints the current board condition in a user readable format'''
def print_board(board):
    letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    size=int((len(board))**0.5)# calculates size based on length of dictionary.
    #print(size)
    print('\n\n') #for readability and spacing

    for i in range(size):
        if i==0:
            for k in range(size):
                print(letters[k],end="  ") # prints the letters on top of the grid (columns)
            print('\n')

        else:
            print('|  '*size)
        for j in range(size):
            if j<(size-1):
                print (board[(i,j)]+'--',end='')# prints the grid points in between the --

            else:
                print (board[(i,j)] + ' ',i)    #prints the row number if its the last iteration


# Test code for 3.5 here [The code in this cell should be commented]

# board={(0, 0): '●', (0, 1): '●', (0, 2): '●', (0, 3): '●', (0, 4): '●', (0, 5): '●', (0, 6): '●', (0, 7): '●', (0, 8): '●', (1, 0): ' ', (1, 1): ' ', (1, 2): '○', (1, 3): ' ', (1, 4): ' ', (1, 5): ' ', (1, 6): ' ', (1, 7): ' ', (1, 8): ' ', (2, 0): ' ', (2, 1): ' ', (2, 2): ' ', (2, 3): '●', (2, 4): ' ', (2, 5): ' ', (2, 6): ' ', (2, 7): ' ', (2, 8): ' ', (3, 0): ' ', (3, 1): ' ', (3, 2): ' ', (3, 3): ' ', (3, 4): ' ', (3, 5): ' ', (3, 6): ' ', (3, 7): ' ', (3, 8): ' ', (4, 0): ' ', (4, 1): ' ', (4, 2): ' ', (4, 3): ' ', (4, 4): ' ', (4, 5): ' ', (4, 6): ' ', (4, 7): ' ', (4, 8): ' ', (5, 0): ' ', (5, 1): ' ', (5, 2): ' ', (5, 3): ' ', (5, 4): ' ', (5, 5): ' ', (5, 6): ' ', (5, 7): ' ', (5, 8): ' ', (6, 0): ' ', (6, 1): ' ', (6, 2): ' ', (6, 3): ' ', (6, 4): ' ', (6, 5): ' ', (6, 6): ' ', (6, 7): ' ', (6, 8): ' ', (7, 0): ' ', (7, 1): ' ', (7, 2): ' ', (7, 3): ' ', (7, 4): ' ', (7, 5): ' ', (7, 6): ' ', (7, 7): ' ', (7, 8): ' ', (8, 0): '●', (8, 1): ' ', (8, 2): ' ', (8, 3): ' ', (8, 4): ' ', (8, 5): ' ', (8, 6): ' ', (8, 7): ' ', (8, 8): '●'}
# print_board(board)



 # Implement code for 3.6 here
'''returns a list of available moves i.e. unoccupied positions'''
def check_available_moves(board):
    available_moves=[] #initializes empty list to store keys who have empty values
    for key in board.keys():
        if board[key]==" ":
            available_moves.append((key))
    return (available_moves)









# Test code for 3.6 here [The code in this cell should be commented]

# def is_occupied(board,x,y):
#     if board[(x,y)]==' ':
#         return False
#     else:
#         return True

# board={(0, 0): '●', (0, 1): '●', (0, 2): '●', (0, 3): '●', (0, 4): '●', (0, 5): '●', (0, 6): '●', (0, 7): '●', (0, 8): '●', (1, 0): ' ', (1, 1): ' ', (1, 2): '○', (1, 3): ' ', (1, 4): ' ', (1, 5): ' ', (1, 6): ' ', (1, 7): ' ', (1, 8): ' ', (2, 0): ' ', (2, 1): ' ', (2, 2): ' ', (2, 3): '●', (2, 4): ' ', (2, 5): ' ', (2, 6): ' ', (2, 7): ' ', (2, 8): ' ', (3, 0): ' ', (3, 1): ' ', (3, 2): ' ', (3, 3): ' ', (3, 4): ' ', (3, 5): ' ', (3, 6): ' ', (3, 7): ' ', (3, 8): ' ', (4, 0): ' ', (4, 1): ' ', (4, 2): ' ', (4, 3): ' ', (4, 4): ' ', (4, 5): ' ', (4, 6): ' ', (4, 7): ' ', (4, 8): ' ', (5, 0): ' ', (5, 1): ' ', (5, 2): ' ', (5, 3): ' ', (5, 4): ' ', (5, 5): ' ', (5, 6): ' ', (5, 7): ' ', (5, 8): ' ', (6, 0): ' ', (6, 1): ' ', (6, 2): ' ', (6, 3): ' ', (6, 4): ' ', (6, 5): ' ', (6, 6): ' ', (6, 7): ' ', (6, 8): ' ', (7, 0): ' ', (7, 1): ' ', (7, 2): ' ', (7, 3): ' ', (7, 4): ' ', (7, 5): ' ', (7, 6): ' ', (7, 7): ' ', (7, 8): ' ', (8, 0): '●', (8, 1): ' ', (8, 2): ' ', (8, 3): ' ', (8, 4): ' ', (8, 5): ' ', (8, 6): ' ', (8, 7): ' ', (8, 8): '●'}
# print(check_available_moves(board))
#expected output [(1, 0), (1, 1), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (2, 0), (2, 1), (2, 2), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (4, 7), (4, 8), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7), (5, 8), (6, 0), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5), (6, 6), (6, 7), (6, 8), (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (7, 5), (7, 6), (7, 7), (7, 8), (8, 1), (8, 2), (8, 3), (8, 4), (8, 5), (8, 6), (8, 7)]



 # Implement code for 3.7 here
'''Initializes 4 empty lists to store all possible winning conditions based on the size of the grid and iterates through all to check if there is a winner. '''
def check_for_winner(board):
    size=int(len(board)**0.5)

    #print(size)
    keys=[]
    for key in board.keys():
        keys.append(key)

    row_5=[]
    col_5=[]
    diag_l=[]
    diag_r=[]

    for i in range(size):
        for j in range(size-4):
            row_5.append([(i,j),(i,j+1),(i,j+2),(i,j+3),(i,j+4)]) #stores list of winning row combinations inside a list

    for i in range(size):
        for j in range(size-4):
            col_5.append([(j,i),(j+1,i),(j+2,i),(j+3,i),(j+4,i)]) #stores list of winning column combinations inside a list

    for i in range(size-4):
        for j in range(size-4):
            diag_l.append([(i,j),(i+1,j+1),(i+2,j+2),(i+3,j+3),(i+4,j+4)]) #stores list of winning left to right diagonal combinations inside a list

    for i in range(size-4):
        for j in range(size-1,3,-1):
            diag_r.append([(i,j),(i+1,j-1),(i+2,j-2),(i+3,j-3),(i+4,j-4)])#stores list of winning right to left diagonal combinations inside a list

    flag=0 # flag which goes up if winning condition is met.


    for i in row_5:
        j=0
        if board[i[j]]!=" " and board[i[j]]==board[i[j+1]] and board[i[j+1]]==board[i[j+2]] and board[i[j+2]]==board[i[j+3]] and board[i[j+3]]==board[i[j+4]]: # checks if all values in the list of lists are the same for all combinations.
            #print(board[i[j]]," Winner")
            flag=1
            return (board[i[j]]) #returns winning stone value
            break
        else:
            continue

    for i in col_5:
        j=0
        if board[i[j]]!=" " and board[i[j]]==board[i[j+1]] and board[i[j+1]]==board[i[j+2]] and board[i[j+2]]==board[i[j+3]] and board[i[j+3]]==board[i[j+4]]:
            #print(board[i[j]]," Winner")
            flag=1
            return (board[i[j]])
            break
        else:
            continue

    for i in diag_l:
        j=0
        if board[i[j]]!=" " and board[i[j]]==board[i[j+1]] and board[i[j+1]]==board[i[j+2]] and board[i[j+2]]==board[i[j+3]] and board[i[j+3]]==board[i[j+4]]:
            #print(board[i[j]]," Winner")
            flag=1
            return (board[i[j]])
            break
        else:
            continue

    for i in diag_r:
        j=0
        if board[i[j]]!=" " and board[i[j]]==board[i[j+1]] and board[i[j+1]]==board[i[j+2]] and board[i[j+2]]==board[i[j+3]] and board[i[j+3]]==board[i[j+4]]:
            #print(board[i[j]]," Winner")
            flag=1
            return (board[i[j]])
            break
        else:
            continue
    if flag==0: #checks if winning condition has been met yet.
        if check_available_moves(board)==[]: #calls on the check available moves function to see if any positions are empty.
            return("Draw") #returns draw if there are no possible available moves.
    else:
        return # returns none if the board is still playable.





# Test code for 3.7 here [The code in this cell should be commented]
# board={(0, 0): '○', (0, 1): '○', (0, 2): '○', (0, 3): '○', (0, 4): '○', (0, 5): '○', (0, 6): '○', (0, 7): '○', (0, 8): '●', (1, 0): '●', (1, 1): '●', (1, 2): '●', (1, 3): '●', (1, 4): '○', (1, 5): '○', (1, 6): '○', (1, 7): '○', (1, 8): '●', (2, 0): '●', (2, 1): '●', (2, 2): '●', (2, 3): '●', (2, 4): '○', (2, 5): '○', (2, 6): '○', (2, 7): '○', (2, 8): '●', (3, 0): '●', (3, 1): '●', (3, 2): '●', (3, 3): '●', (3, 4): '○', (3, 5): '○', (3, 6): '○', (3, 7): '○', (3, 8): '●', (4, 0): '○', (4, 1): '○', (4, 2): '○', (4, 3): '○', (4, 4): '●', (4, 5): '●', (4, 6): '●', (4, 7): '●', (4, 8): '○', (5, 0): '●', (5, 1): '●', (5, 2): '●', (5, 3): '●', (5, 4): '○', (5, 5): '○', (5, 6): '○', (5, 7): '○', (5, 8): '●', (6, 0): '●', (6, 1): '●', (6, 2): '●', (6, 3): '●', (6, 4): '○', (6, 5): '○', (6, 6): '○', (6, 7): '○', (6, 8): '●', (7, 0): '●', (7, 1): '●', (7, 2): '●', (7, 3): '●', (7, 4): '○', (7, 5): '○', (7, 6): '○', (7, 7): '○', (7, 8): '●', (8, 0): '●', (8, 1): '●', (8, 2): '●', (8, 3): '●', (8, 4): '○', (8, 5): '○', (8, 6): '○', (8, 7): '○', (8, 8): '●'}
# print(check_for_winner(board))
# expected output ○
# #print(len(row_5))
# #print(len(col_5))
# #print(len(diag_l))
# #print(len(diag_r))



 # Implement code for 3.8 here
def random_computer_player(board, player_move):
    '''Takes the board and previous player move as input to return an appropriate move from the computer'''
    letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    split_1=player_move.split()# converts user input to indices
    x=int(split_1[0])
    y=int(letters.index(split_1[1]))

    keys=board.keys()
    #print(keys)
    rcp=[(x-1,y-1),(x-1,y),(x-1,y+1),(x,y-1),(x,y+1),(x+1,y-1),(x+1,y),(x+1,y+1)] # possible values considering previous player move as the centre.
    rcp_new=[]
    rcp_ret=[]
    for i in range(len(rcp)):
        if (rcp[i] in keys)==True:
            rcp_new.append(rcp[i])# appends all in board values to a new list
    for i in range(len(rcp_new)):
        if (is_occupied(board,rcp_new[i][0],rcp_new[i][1])==False):
            rcp_ret.append(rcp_new[i]) # appends all empty position values to a new list
    if rcp_ret==[]:
        cab=check_available_moves(board)
        for item in cab:
            rcp_ret.append(item)
    #print(rcp_ret)
    ret_val= rcp_ret[random.randrange(0,len(rcp_ret))] #decides the indices using randrange function to give equal probability to all indices from the list of empty keys
    return (str(ret_val[0])+" "+letters[ret_val[1]]) #returns value in the user format





# Test code for 3.8 here [The code in this cell should be commented]


# board={(0, 0): '○', (0, 1): ' ', (0, 2): '○', (0, 3): '○', (0, 4): '○', (0, 5): '○', (0, 6): '○', (0, 7): '○', (0, 8): '●', (1, 0): '●', (1, 1): '●', (1, 2): '●', (1, 3): '●', (1, 4): '○', (1, 5): '○', (1, 6): '○', (1, 7): '○', (1, 8): '●', (2, 0): '●', (2, 1): '●', (2, 2): '●', (2, 3): '●', (2, 4): '○', (2, 5): '○', (2, 6): '○', (2, 7): '○', (2, 8): '●', (3, 0): '●', (3, 1): '●', (3, 2): '●', (3, 3): ' ', (3, 4): ' ', (3, 5): ' ', (3, 6): '○', (3, 7): '○', (3, 8): '●', (4, 0): '○', (4, 1): '○', (4, 2): '○', (4, 3): ' ', (4, 4): '●', (4, 5): ' ', (4, 6): '●', (4, 7): '●', (4, 8): '○', (5, 0): '●', (5, 1): '●', (5, 2): '●', (5, 3): ' ', (5, 4): ' ', (5, 5): ' ', (5, 6): '○', (5, 7): '○', (5, 8): '●', (6, 0): '●', (6, 1): '●', (6, 2): '●', (6, 3): '●', (6, 4): '○', (6, 5): '○', (6, 6): '○', (6, 7): '○', (6, 8): '●', (7, 0): '●', (7, 1): '●', (7, 2): '●', (7, 3): '●', (7, 4): '○', (7, 5): '○', (7, 6): '○', (7, 7): '○', (7, 8): '●', (8, 0): '●', (8, 1): '●', (8, 2): '●', (8, 3): '●', (8, 4): '○', (8, 5): '○', (8, 6): '○', (8, 7): '○', (8, 8): '●'}

# res=random_computer_player(board,'4 e')
# print("Comp move",res)

#expected output [(3, 3), (3, 4), (3, 5), (4, 3), (4, 5), (5, 3), (5, 4), (5, 5)]
#Comp move 4 f


 # Implement code for 3.9 here
'''Enables user to play the game.'''
def play_game():
    board={}
    letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    while(True):# to keep the function running in a loop.

        game_menu()
        choice=(input("\nEnter choice 1-5: "))
        if choice=='1':
            while(True): # loop to validate user input
                size=int(input("\nEnter board size in range 5 to 26: ")) # 5 because minimum condition for a winner and 26 as there can only be 26 letters
                turn=1
                if(size>=5 and size<26):
                    break
                else:
                    print("\nInvalid Input...Try Again")
                    pass
            while(True): #loop to validate user input
                mode=input("\nEnter mode PvP or PvC: ")
                if mode=="PVP" or mode=="pvp" or mode=="pVp" or mode=="Pvp" or mode=="PVC" or mode=="pvc" or mode=="pVc" or mode=="Pvc":

                    break
                else:
                    print("\n\nInvalid Mode, Please choose PVP or PVC\n\n")
                    pass
            board=create_board(size)#creates board according to user inputted size
            user_pos=[]
            letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
            for i in range (size):
                for j in range(size):
                    user_pos.append(str(i)+" "+letters[j])# creates a list of all possible user input values according to size to validate user input for position.

            print_board(board)#prints the board after initialisation.
            print("\n\nSelect option 3 to start placing the stones...")
        elif choice=='2':
            if len(board)==0: #checks if input 2 has been given before board initialisation.
                print("\nPlease choose option 1 to start and enter dimensions to view the board...")
                pass
            else:
                print_board(board)
        elif choice=='3':
            while(1):
                if(turn%2!=0):#checks if turn is odd  for player 1 input
                    while(True):
                        while(1):#error handling for position format and repeat position input.
                            position=input("\n\nPlayer 1 enter position (ex. '2 f') or enter 1 to exit to the main menu: ")
                            if position!='1' and position in user_pos:
                                #split_1=[]
                                split_1=position.split(" ")
                                x=int(split_1[0])
                                y=int(letters.index(split_1[1]))
                                if is_occupied(board,x,y)==False:
                                    break
                                else:
                                    print("\noccupied position...Try again")
                                    pass
                            elif position not in user_pos and position!='1':
                                print("\nInvalid Input...Please check the format.\n")
                                pass
                            else:
                                break

                        if position in user_pos or position=='1':
                            break
                        else:
                            print("\nInvalid Input...Please check the format.\n")
                            pass


                    if position =='1':
                        while(True): #input validation loop
                            inp=input("Enter '1' to enter the main menu or '2' to continue:")
                            if inp in ['1','2']:
                                break
                            else:
                                print("\n\nInvalid Input...Please choose from 1 and 2")
                                pass

                        if inp=='1':
                            for i in range(size):
                                for j in range(size):
                                    board[(i,j)]=" "

                            break

                        elif inp=='2':
                            print("\n\nContinuing...")
                            pass
                    else:
                        player1=position

                        stone='●'
                        turn+=1

                        if place_on_board(board,stone,position)==True: #places stone and returns true
                            print("\n\nPLAYER 1:\n")
                            print_board(board)
                            check=check_for_winner(board)#checks for winner after succesful placement
                            if check=='●' or check=='○':
                                print("\n",check," Wins the game")
                                break
                            elif  check=="Draw":
                                print("\nDraw")
                                break
                            else:
                                pass

                elif(turn%2==0):#even player i.e. player 2 or computer

                    if mode=="PvP" or mode=='pvp' or mode=="Pvp":
                        while(True):
                            while(1):
                                position=input("\n\nPlayer 2 enter position (ex. '2 f') or enter 1 to exit to the main menu: ")
                                if position!='1' and position in user_pos:
                                    split_1=position.split(" ")
                                    x=int(split_1[0])
                                    y=int(letters.index(split_1[1]))
                                    if is_occupied(board,x,y)==False:
                                        break
                                    else:
                                        print("\n Occupied position...Please try again.")
                                        pass
                                elif position not in user_pos and position!='1':
                                    print("\nInvalid Input...Please check the format.\n")
                                    pass
                                else:
                                    break


                            if position in user_pos or position=='1':
                                break
                            else:
                                print("\nInvalid Input...Please check the format.\n")
                                pass

                        if position =='1':
                            while(True):
                                inp=input("\n\nEnter 1 to restart the game or 2 to continue:")
                                if inp in ['1','2']:
                                    break
                                else:
                                    print("\n\nInvalid Input...Please choose from 1 and 2")
                                    pass
                            if inp=='1':
                                for i in range(size):
                                    for j in range(size):
                                        board[(i,j)]=" "
                                break

                            elif inp=='2':
                                print("\n\nContinuing...")
                                pass

                        else:

                            stone='○'
                            turn+=1

                            if place_on_board(board,stone,position)==True:
                                print("\nPLAYER 2:\n")
                                print_board(board)
                                check=(check_for_winner(board))
                                if check=='●' or check=='○':
                                    print("\n",check," Wins the game")
                                    break
                                elif check=="Draw":
                                    print('\nDraw')
                                    break
                                else:
                                    pass

                    elif mode=="PVC" or mode=="pvc" or mode=="Pvc":


                        position= random_computer_player(board, player1)#calls function to get position.
                        stone='○'
                        turn+=1
                        if place_on_board(board,stone,position)==True:
                            print("\nCOMPUTER:",position,"\n")
                            print_board(board)
                            check=(check_for_winner(board))
                            if check=='●' or check=='○':
                                print("\n",check,"Wins the game")
                                break
                            elif  check=="Draw":
                                print("\nDraw")
                                break
                            else:
                                pass


        elif choice=='4': # resets the game
            print("\n\nReset. Please select option 1 to start a new game...")
            pass
#             size=int(input("\n\nEnter board size:"))
#             turn=1
#             mode=input("\n\nEnter mode PvP or PvC: ")
#             board=create_board(size)


        elif choice=='5':#Exit game
            print('\n\nExiting the game. Thankyou for playing.\n\n')
            return

        elif choice not in ['1','2','3','4','5']:#error handling for choice input
            print("\n\nInvalid Option Please choose an option from 1-5 \n\n")
            pass


#### Test code for 3.9 here [The code in this cell should be commented]


play_game()

# Run the game (Your tutor will run this cell to start playing the game)



if __name__ == '__main__':
    # Start interactive game
    play_game()

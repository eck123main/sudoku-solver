import tkinter as tk
from tkinter import messagebox
import time

board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

root = tk.Tk()

cells = []

for i in range(9):
    row = []
    for j in range(9):
        row.append(None)
    cells.append(row)

for i in range(9):
    for j in range(9):
        e = tk.Entry(root, width=3, font=('Arial', 18), justify='center')
        e.grid(row=i, column=j, padx=2, pady=2)
        if board[i][j] != 0:
            e.insert(0, str(board[i][j]))
        cells[i][j] = e

def update_gui(curr=None):
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0, tk.END)
            if board[i][j] != 0:
                cells[i][j].insert(0, str(board[i][j]))
            cells[i][j].config(fg = 'black')
    if curr:
        row, col = curr
        cells[row][col].config(fg ='blue')  
    root.update()
    time.sleep(0.05)  # custom time chosen to show blue iteration
    
    
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def checkvalid(board, row, col, n):
    for i in range(9):
        if board[row][i] == n: # checks rows
            return False
        
        if board[i][col] == n: # checks columns
            return False
        
    boxrow = row // 3 * 3 #this finds what box n is in (rows, column)
    boxcol = col // 3 * 3
    for i in range(boxrow, boxcol + 3): # get all 3 rows
        for j in range(boxrow, boxcol + 3): # get all 3 columns
            if board[i][j] == n:
                return False
    return True

def solve(board):
    empty = find_empty(board)
    if not empty:
        return True
    row, col = empty
    for n in range(1, 10):
        if checkvalid(board, row, col, n):
            board[row][col] = n
            if solve(board):
                return True
            board[row][col] = 0
    return False

# for visualizing
def solve_steps(board):
    empty = find_empty(board)
    if not empty:
        return True
    row, col = empty
    for n in range(1, 10):
        if checkvalid(board, row, col, n):
            board[row][col] = n
            update_gui(curr=(row, col)) # highlight the backtrack sep
            if solve_steps(board):
                return True
            board[row][col] = 0
            update_gui(curr=(row, col))  
    return False

# set boardd up
def prep_board():
    for i in range(9):
        for j in range(9):
            val = cells[i][j].get() # read curr value 
            if val.isdigit():
                board[i][j] = int(val)
            else:
                board[i][j] = 0

def solve_button():
    prep_board()
    if solve(board):
        update_gui()
    else:
        messagebox.showinfo("Sudoku Solver", "No solution exists! Dont place duplicates on rows and columns!")

def show_process():
    prep_board()
    if not solve_steps(board):
        messagebox.showinfo("Sudoku Solver", "No solution exists! Dont place duplicates on rows and columns!")

def clear_board():
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0, tk.END)
            board[i][j] = 0

tk.Button(root, text="Solve", command=solve_button).grid(row=9, column=0, columnspan=3, pady=10)
tk.Button(root, text="Show process", command=show_process).grid(row=9, column=3, columnspan=3, pady=10)
tk.Button(root, text="Clear", command=clear_board).grid(row=9, column=6, pady=10)

root.mainloop()

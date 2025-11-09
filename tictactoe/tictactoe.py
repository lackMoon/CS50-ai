"""
Tic Tac Toe Player
"""
import copy

X = "X"
O = "O"
EMPTY = None

board_rows = 3
board_cols = 3
maxValue = float('inf')
minValue = float('-inf')

def moves_in_horizontally(board):
    for row in range(board_rows):
        cell = board[row][0]
        equal = True
        for col in range(board_cols):
            if board[row][col] != cell:
                equal = False
                break
        if equal == True:
            return cell
    return None

def moves_in_vertically(board):
    for col in range(board_cols):
        cell = board[0][col]
        equal = True
        for row in range(board_rows):
            if board[row][col] != cell:
                equal = False
                break
        if equal == True:
            return cell
    return None

def moves_in_diagonally(board):
    cell = board[0][0]
    for row in range(board_rows):
        if board[row][row] != cell:
            return None
    return cell

def moves_in_antidiagonally(board):
    cell = board[0][board_cols - 1]
    for row in range(board_rows):
        if board[row][board_cols - 1 - row] != cell:
            return None
    return cell

def max_value(before,board):
    value = float('-inf')
    if terminal(board):
        return (utility(board),None)
    move_actions = actions(board)
    for action in move_actions:
        v = min_value(value,result(board,action))[0]
        if v > value:
            value = v
            optimal_action = action
        if before is not None and v >= before:
            break
    return (value,optimal_action)

def min_value(before,board):
    value = float('inf')
    if terminal(board):
        return (utility(board),None)
    move_actions = actions(board)
    optimal_action = ()
    for action in move_actions:
        v = max_value(value,result(board,action))[0]
        if v < value:
            value = v
            optimal_action = action
        if before is not None and v <= before:
            break
    return (value,optimal_action)


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_nums = 0
    o_nums = 0
    for row in board:
        for cell in row:
            if cell == X:
                x_nums += 1
            elif cell == O:
                o_nums += 1
    return X if (x_nums == 0 and o_nums == 0) or x_nums <= o_nums else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    action = set()
    for i in range(board_rows):
        for j in range(board_cols):
            if board[i][j] == EMPTY:
                action.add((i, j))
    return action


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    move_row = action[0]
    move_col = action[1]
    if move_row < 0 or move_row >= board_rows or move_col < 0 or move_col > board_cols:
         raise RuntimeError("Invalid action")
    result_board = copy.deepcopy(board)
    result_board[move_row][move_col] = player(board)
    return result_board

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    helpers = [moves_in_horizontally,moves_in_vertically,moves_in_diagonally,moves_in_antidiagonally]
    for fn in helpers:
        moves = fn(board)
        if moves is not None:
            return moves
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True
    for row in board:
        if EMPTY in row:
            return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    win = winner(board)
    if win is None:
        return 0
    return 1 if win == X else -1


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if board == initial_state():
        return (board_rows // 2, board_cols // 2)
    return max_value(None,board)[1] if player(board) == X else min_value(None,board)[1]

import random

#Declare constants
MINES = -1
INCREMENT = 1
FLAG = '\u2691'
UNKNOWN = '?'
EASY_TRESHOLD = 0.10
MEDIUM_TRESHOLD = 0.30
DIFFICULT_TRESHOLD = 0.50

#Q. 1.1 - Initialize a board with a given value
def init_board(nb_rows, nb_cols, value):
    """
    Construct and return a 2D list with `nb_rows` rows and `nb_cols` columns,
    where each element is equal to `value`. Each inner list must be a distinct
    copy.
    
    Parameters:
    nb_rows (int): Number of rows in the board.
    nb_cols (int): Number of columns in the board.
    value (any): Value to fill each cell with.

    Returns:
    list[list]: A 2D list representing the board

    Examples:
    >>> init_board(3, 3, 0)
    [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    >>> init_board(2, 2, '?')
    [['?', '?'], ['?', '?']]
    >>> init_board(4, 4, 2)
    [[2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2]]
    """

    #Empty list to hold rows
    board = []
    
    #Add value to the row
    for i in range(nb_rows):
        row =[]
        for j in range(nb_cols):
            row.append(value)
        
        #Add row to board
        board.append(row)
    return board

#Q. 1.2 - Count how many times a value appears on the board
def count_total(board, value):
    """
    Count how many times a value appears in a 2D board.

    Parameters:
    board (list[list]): 2D list representing the board.
    value (any): Value to count.

    Returns:
    int: Total number of occurrences of value.
    
    Examples:
    >>> count_total([['?', '4', '?'], ['2', '?', '?']], '?')
    4
     >>> count_total([['?', '?'], ['?', 'X']], '?')
    3
    >>> count_total([[1, 2], [2, 2]], 2)
    3
    """
    count = 0
    
    #Iterate over each row, and cell in the row
    for i in board:
        for element in i:
            if element == value:
                count += INCREMENT
    return count

#Q. 1.3 - Check if a position is within board boundaries
def is_valid_position(board, row, col):
    """
    Check if the specified position is within board boundaries.

    Parameters:
    board (list[list]): 2D board.
    row (int): Row index.
    col (int): Column index.

    Returns:
    bool: True if position is valid, False otherwise.

    Examples:
    >>> board = init_board(5, 5, 0)
    >>> is_valid_position(board, 2, 2)
    True
    >>> is_valid_position(board, 1, 1)
    True
    >>> is_valid_position(board, -1, 0)
    False
    """
    
    #Check if row/column are within valid range
    if row < 0 or row >= len(board):
        return False
    if col < 0 or col >= len(board[0]):
        return False
    return True

#Q. 1.4 - Get all valid neighboring positions around a cell
def get_neighbour_positions(board, row, col):
    """
    Get all valid neighboring positions around a given cell.

    Parameters:
    board (list[list]): 2D board.
    row (int): Row index of the cell.
    col (int): Column index of the cell.

    Returns:
    list[list[int]]: List of [row, col] positions of valid neighbors.

    Examples:
    >>> board = init_board(3, 3, 0)
    >>> get_neighbour_positions(board, 1, 1)
    [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]]
    get_neighbour_positions(board, 2, 1)
    [[1, 0], [1, 1], [1, 2], [2, 0], [2, 2]]
    >>>get_neighbour_positions(init_board(3, 3, 0), 0, 3)
    [[0, 2], [1, 2]]
    """
    adjacent_neighbour = []
    
    #Loop over all 8 surrounding directions (-1, 0, 1)
    for row_offset in [-1, 0, 1]:
        for col_offset in [-1, 0, 1]:
            
            #Skip the current cell itself
            if not (row_offset == 0 and col_offset == 0):
                neighbour_row = row + row_offset
                neighbour_col = col + col_offset
                
                #Only add if the position is inside the board
                if is_valid_position(board, neighbour_row, neighbour_col):
                    adjacent_neighbour.append([neighbour_row, neighbour_col])
                    
    return adjacent_neighbour
                 
#Q. 1.5 - Count how many neighbors match a given value
def count_neighbours(board, row, col, value):
    """
    Count how many neighboring cells have a given value.

    Parameters:
    board (list[list]): 2D board.
    row (int): Row index.
    col (int): Column index.
    value (any): Value to check for.

    Returns:
    int: Number of neighbors with the given value.

    Examples:
    >>> count_neighbours([[0,1,0],[1,0,1],[0,1,0]], 1, 1, 1)
    4
    >>> count_neighbours([[0,0],[0,0]], 0, 0, 0)
    3
    >>> count_neighbours([[1,1,1],[1,0,1],[1,1,1]], 1, 1, 1)
    8
    """
    adjacent_positions = get_neighbour_positions(board, row, col)
    match_count = 0
    
    #Check each neighbour position
    for position in adjacent_positions:
        neighbour_row = position[0]
        neighbour_col = position[1]
        
        #Count if it matches the given value
        if value == board[neighbour_row][neighbour_col]:
            match_count += INCREMENT
            
    return match_count

#Q. 2.1 - Generate a random position for a new mine
def new_mine_position(board):
    """
    Generate a random position on the board that does not already contain a mine.

    Parameters:
    board (list[list]): 2D board.

    Returns:
    tuple[int, int]: (row, col) coordinates for the new mine.

    Examples:
    >>> random.seed(202)
    >>> new_mine_position([[0, 0, 0], [0, 0, 0], [0, 0, 0]])
    (1, 2)
    >>> random.seed(202)
    >>> new_mine_position([[1, -1, 0], [0, 0, 1], [1, -1, 1]])
    (1, 2)
    >>> random.seed(202)
    >>> new_mine_position([[-1, 0, 0], [-1, 0, 1], [-1, 0, -1]])
    (1, 2)
    """
    
    #Generate random row and column indices
    position_row = random.randint(0, len(board) - 1)
    position_col = random.randint(0, len(board[position_row]) - 1)
    
    #If the selected cell already contains a mine, pick again
    while board[position_row][position_col] == -1:
        position_row = random.randint(0, len(board) - 1)
        position_col = random.randint(0, len(board[position_row]) - 1)
    
    return (position_row, position_col)

#Q. 2.2 - Place a mine and update neighbor clues
def new_mine(board):
    """
    (list[list[int]]) -> None

    Place a new mine (-1) at a random valid position and
    increment all adjacent cells by 1.

    Examples:
    >>> random.seed(202)
    >>> board = init_board(3, 3, 0)
    >>> new_mine(board)
    >>> board
    [[0, 1, 1], [0, 1, -1], [0, 1, 1]]
    >>> new_mine(board)
    >>> board
    [[1, 2, 2], [1, -1, -1], [1, 2, 2]]
    >>> new_mine(board)
    >>> board
    [[-1, 3, 2], [2, -1, -1], [1, 2, 2]]
    """
    row, col = new_mine_position(board)
    
    #Place mine
    board[row][col] = MINES
    
    #Get neighboring cells to increment their mine count
    neighbour_positions = get_neighbour_positions(board, row, col)
    
    for i, j in neighbour_positions:
        
        #Skip if the neighbour is also a mine
        if board[i][j] != MINES:
            board[i][j] += INCREMENT

#Q. 2.3 - Generate a helper board with mines
def generate_helper_board(nb_rows, nb_cols, nb_mines):
    """
    (int, int, int) -> list[list[int]]

    Generate and return a helper board containing `nb_mines` mines.
    Mines are represented by -1, and numbers represent the count
    of adjacent mines.

    Examples:
    >>> random.seed(202)
    >>> generate_helper_board(5, 5, 7)
    [[0, 0, 2, -1, -1], [1, 1, 3, -1, 3], [2, -1, 4, 2, 2],
    [2, -1, 3, -1, 2], [1, 1, 2, 2, -1]]
    >>> generate_helper_board(4, 4, 0) == init_board(4, 4, 0)
    True
    >>> generate_helper_board(3, 3, 2)
    [[2, -1, 2], [2, -1, 2], [1, 1, 1]]
    """
    board = init_board(nb_rows, nb_cols, 0)
    
    mine_count = 0
    
    #Keep placing mines until the desired number is reached
    while mine_count < nb_mines:
        new_mine(board)
        
        #Count total mines so far
        mine_count = 0
        for row in board:
            for cell in row:
                if cell == MINES:
                    mine_count += INCREMENT
    return board

#Q. 3.1: Flagging cells
def flag(board, row, col):
    """
    (list[list[str]], int, int) -> None

    Toggle a flag at position (row, col). If '?' → '⚑', if '⚑' → '?'. Otherwise
    do nothing.

    Examples:
    >>> board = [['1', '1', '1', '0'], ['1', '?', '1', '0'],
    ['?', '?', '?','?']]
    >>> flag(board, 1, 1)
    >>> board
    [['1', '1', '1', '0'], ['1','⚑', '1', '0'], ['?', '?', '?', '?']]
    >>> board = [['1', '1', '1', '0'], ['1','⚑', '1', '0'],
    ['?', '?', '?', '?']]
    >>> flag(board, 1, 1)
    >>> board
    [['1', '1', '1', '0'], ['1', '?', '1', '0'], ['?', '?', '?', '?']]
    >>> board = [['1', '1', '1', '0'], ['1', '?', '1', '0'],
    ['?', '?', '?', '?']]
    >>> flag(board, 2, 1)
    >>> board
    >>> [['1', '1', '1', '0'], ['1', '?', '1', '0'], ['?', '⚑', '?', '?']]
    
    """
    if board[row][col] == UNKNOWN:
        board[row][col] = FLAG
    elif board[row][col] == FLAG:
        board[row][col] = UNKNOWN

#Q. 3.2: Reveal a cell
def reveal(helper_board, game_board, row, col):
    """
    (list[list[int]], list[list[str]], int, int) -> None

    Reveal a cell at (row, col). If it is a mine (-1), raise AssertionError.
    Otherwise, display the corresponding number on the game board.

    Examples:
    >>> helper_board = [[2, -1, 1], [-1, 4, 3], [2, -1, -1]]
    >>> game_board = init_board(3, 3, '?')
    >>> game_board
    [['?', '?', '?'], ['?', '?', '?'], ['?', '?', '?']]
    >>> reveal(helper_board, game_board, 1, 1)
    >>> game_board
    [['?', '?', '?'], ['?', '4', '?'], ['?', '?', '?']]
    >>> reveal(helper_board, game_board, 1, 0)
    Traceback (most recent call last):
    AssertionError: BOOM! You lost.
    >>> reveal(helper_board, game_board, 1, 2))
    >>> game board
    [['?', '?', '?'], ['?', '?', '3'], ['?', '?', '?']]
    """
    if helper_board[row][col] == MINES:
        raise AssertionError('BOOM! You lost.')
    else:
        game_board[row][col] = str(helper_board[row][col])

#Q. 3.3 : Print a board
def print_board(board):
    """
    Print a 2D board in a formatted way, with each row separated by a newline
    and each cell separated by a space.
    
    Parameters:
    board (list[list]): 2D list to print.

    Returns:
    None

    Examples:
    >>> board = [[0,1],[1,0]]
    >>> print_board(board)
    0 1
    1 0
    >>> board = [['?','\u2691']]
    >>> print_board(board)
    ? ⚑
    >>> board = [list('002⚑?'), list('113⚑?'), list('??4??'), list('?'*5),
    list('?'*5)]
    >>> print_board(board)
    0 0 2 ⚑ ?
    1 1 3 ⚑ ?
    ? ? 4 ? ?
    ? ? ? ? ?
    ? ? ? ? ?

    """
    for row in board:
        print(' '.join(row))

#Question 4: Playing the game 
def play():
    """
    () -> None

    Run an interactive game of Minesweeper in the console.
    Allows the user to choose board size and difficulty, then play
    until they win or trigger a mine.
    """
    
    #Q.4.1 : Initializing the boards
    nb_rows = int(input("Enter number of rows for the board: "))
    nb_cols = int(input("Enter number of columns for the board: "))
    difficulty = input("Choose a difficulty from [EASY, MEDIUM, HARD]: ")
    
    #Determine mine count by difficulty
    if difficulty == "EASY":
        nb_mines = int(nb_rows * nb_cols * EASY_TRESHOLD)
    elif difficulty == "MEDIUM":
        nb_mines = int(nb_rows * nb_cols * MEDIUM_TRESHOLD)
    else:
        nb_mines = int(nb_rows * nb_cols * DIFFICULT_TRESHOLD)
    
    helper_board = generate_helper_board(nb_rows, nb_cols, nb_mines)
    game_board = init_board(nb_rows, nb_cols, UNKNOWN)

    #Gameplay loop
    nb_non_mines = (nb_cols * nb_rows) - nb_mines
    revealed_count = 0

    while revealed_count < nb_non_mines:
        
        #Display remaining mines
        flag_count = count_total(game_board, FLAG)
        remaining_mines = nb_mines - flag_count
        print("Current Board: (" + str(remaining_mines) + " mines remaining)")
        print_board(game_board)
        
        #Ask player action: reveal or flag
        reveal_or_flag = int(input("Choose 0 to reveal or 1 to flag: "))
        row = int(input("Which row? "))
        column = int(input("Which column? "))
        
        if reveal_or_flag == 0:
            reveal(helper_board, game_board, row, column)
        else:
            flag(game_board, row, column)

        #Count again revealed cells
        revealed_count = 0
        for row in game_board:
            for cell in row:
                if cell != FLAG and cell != UNKNOWN:
                    revealed_count += INCREMENT

    #Q. 4.3: Congratulating the user
    #Flag all unflagged mines 
    for row in range(nb_rows):
        for col in range(nb_cols):
            if game_board[row][col] == UNKNOWN:
                game_board[row][col] = FLAG

    #Print board
    print("Congratulations! You won!")
    print("Final Board:")
    print_board(game_board)
            
#Q. 5.1 - Solve a single cell using bot logic
def solve_cell(board, row, col, left_click, right_click):
    """
    (list[list[str]], int, int, function, function) -> None

    Apply naive Minesweeper logic to cell (row, col):
    - If number of adjacent flags == cell number → reveal all '?' neighbors.
    - If number of revealed cells == number of safe cells → flag remaining '?'.
    """

    #Only process if the current cell is a number (0-8)
    if board[row][col] in ['0', '1', '2', '3', '4', '5', '6', '7', '8']:
        
        #Get all valid neighboring positions around this cell
        neighbours = get_neighbour_positions(board, row, col)
        
        adjacent_flag = 0
        hidden_cells = []
        revealed_cells = 0
        
        #Analyze the neighboring cells
        for i, j in neighbours:
            if board[i][j] == FLAG:
                adjacent_flag += INCREMENT #count flagged cells
            elif board[i][j] != '':
                hidden_cells.append((i,j)) #Keep track of hidden neighbors
            else:
                revealed_cells += INCREMENT
            
        adjacent_mines = int(board[row][col])
        total_neighbours = len(neighbours)
        non_mines = total_neighbours - adjacent_mines
        
        #Reveal all hidden cells if the right number of flags are placed
        if adjacent_flag == adjacent_mines:
            for i,j in neighbours:
                if board[i][j] == UNKNOWN:
                    left_click(i, j)
        
        #Flag remaining hidden cells if all safe ones are revealed
        if revealed_cells == non_mines:
            for i, j in hidden_cells:
                right_click(i, j)
                
#Q. 5.2- Auto-solve entire board                
def solve(board, left_click, right_click):
    """
    (list[list[str]], function, function) -> None

    While there are still hidden cells ('?'), repeatedly call solve_cell
    on all positions of the board.
    """
    # Flag to track if there are still hidden cells ('?') on the board
    found_quest_mark = True

    #Keep looping until no hidden cells are left to process
    while found_quest_mark:

        #Assume initially no unknown found
        found_quest_mark = False

        #Check if there is at least on unknown on the board
        for row in board:
            for cell in row:
                if cell == UNKNOWN:

                    #Found a hidden cell, continue solving
                    found_quest_mark = True 
        
        #Go through every cell in the board
        for i in range(len(board)):
            for j in range(len(board[0])):
                solve_cell(board, i, j, left_click, right_click)

#Bonus: Check consistency of a board
def is_consistent_board(board):
    """
    (list[list[str]]) -> bool

    Return True if all numbered cells are consistent with the number
    of flagged and hidden cells around them, False otherwise.
    """
    for row in range(len(board)):
        for col in range(len(board[0])):
            cell = board[row][col]
            if cell != '' and cell != FLAG:
                value = int(cell)
                neighbours = get_neighbour_positions(board, row, col)
                
                flag_count = 0
                hidden_count = 0
                for r, c in neighbours:
                    if board [r][c] == FLAG:
                        flag_count += INCREMENT
                    elif board[r][c] == UNKNOWN:
                        hidden_count += INCREMENT
                        
                if flag_count > value:
                    return False
                if flag_count + hidden_count < value:
                    return False
    return True

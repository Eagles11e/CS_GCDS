#####################################################################################
#                                                                                   #
#    FILE: Lisker_Ethan_Dotwars                                                     #
#                                                                                   #
#    NAME: Ethan Lisker                                                             #
#                                                                                   #
#    DATE: November 30, 2026                                                        #
#                                                                                   #
#    LOG: Version 1.0:  11/05/2026 - Initial game and functions created             #
#         Version 1.1:  11/11/2026 - Colors added and ships replaced with S over D  #
#         Version 1.11: 11/13/2026 - In-line documentation added to base code       #
#         Version 1.2:  11/15/2026 - Added ships and begun working on sound effects #
#         Version 1.21: 11/17/2026 - Fully implemented sound effects                #
#         Version 1.22: 11/18/2026 - Added play again functionality                 #
#         Version 1.23: 11/20/2026 - Fixed sound effects and created new ones       #
#         Version 1.3:  12/1/2026  - Removed all global variables and removed       #
#                                    winsound issues                                #
#         Version 1.31  12/15/2026 - Fixed 5 lines of documentation's spacing by 4  #
#                                                                                   # 
#    Bugs: None                                                                     #
#                                                                                   #
#    DESCRIPTION: A terminal Battleship game in Python featuring a 5x5 board,       #
#                 2 randomly placed hidden ships, 10 turns, input validation,       #
#                 hit/miss detection, and color output.                             #
#                                                                                   #
#    CHALLENGES: Color Output, Ship Size, Custom Game, Sound Effects                #
#####################################################################################

import random                                                                                                    # Used to pick random ship placements
import time                                                                                                      # Used to time missile flight before impact
import pygame                                                                                                    # Library for playing custom WAV sound effects
import winsound                                                                                                  # Built-in Windows module for beeping

def init_board(board):
    """
    Description: Initializes the game board by filling every cell
                 with an empty space.
    Parameters:  board (list) - 2D list representing the game board
    Returns:     nothing
    """
    size = len(board)                                                                                            # Gets the size of the game board

    for r in range(size):                                                                                        # Iterates through each row
        for c in range(size):                                                                                    # Iterates through each column
            board[r][c] = " "                                                                                    # Fills the cell with an empty space

def get_custom_settings():
    """
    Description: Allows the player to choose the board size and number
                 of ship spaces while validating the input.
    Parameters:  none
    Returns:     Selected board size and number of ship spaces
    """
    while True:                                                                                                  # Keeps asking until the player enters a valid board size
        try:                                                                                                     # Checks whether the input is a number
            board_size = int(input("Choose board size (5-9): "))                                                 # Gets the player's board size
            if 5 <= board_size <= 9:                                                                             # Checks if the size is within the allowed range
                break                                                                                            # Stops asking when the size is valid
            print("\033[31mBoard size must be between 5 and 9.\033[0m")                                          # Tells the player the valid range
        except ValueError:                                                                                       # Catches inputs that are not whole numbers
            print("\033[31mPlease enter a whole number.\033[0m")                                                 # Tells the player to enter a number

    while True:                                                                                                  # Keeps asking until the player enters valid ship spaces
        try:                                                                                                     # Checks whether the input is a number
            num_dots = int(input("Choose number of ship spaces (4-10): "))                                       # Gets the total hidden spaces
            if 4 <= num_dots <= 10:                                                                              # Checks if the total is within the allowed range
                break                                                                                            # Stops asking when the number is valid
            print("\033[31mShip spaces must be between 4 and 10.\033[0m")                                        # Tells the player the valid range
        except ValueError:                                                                                       # Catches inputs that are not whole numbers
            print("\033[31mPlease enter a whole number.\033[0m")                                                 # Tells the player to enter a number

    return board_size, num_dots                                                                                  # Returns both custom settings

def make_ship_sizes(num_dots):
    """
    Description: Divides the selected number of ship spaces into ships
                 that are either two or three spaces long.
    Parameters:  num_dots (int) - total number of hidden ship spaces
    Returns:     Lengths of the ships to place
    """
    ship_sizes = []                                                                                              # Creates the list of ship lengths
    remaining = num_dots                                                                                         # Starts with all ship spaces left to assign

    while remaining > 0:                                                                                         # Continues until all spaces belong to a ship
        if remaining == 4:                                                                                       # Avoids leaving a single space at the end
            ship_sizes.append(2)                                                                                 # Makes a ship with two spaces
            remaining -= 2                                                                                       # Removes those two spaces from the total
        else:   
            # For all other remaining totals
            ship_length = min(3, remaining)                                                                      # Makes ships up to three spaces long
            ship_sizes.append(ship_length)                                                                       # Adds the new ship size
            remaining -= ship_length                                                                             # Subtracts the spaces used by the ship

    return ship_sizes                                                                                            # Returns the list of ship sizes

def place_ships(board, ship_sizes):
    """
    Description: Randomly places ships of different lengths horizontally
                 or vertically without overlapping or leaving the board.
    Parameters:  board (list) - 2D list representing the game board
                 ship_sizes (list) - lengths of ships to place
    Returns:     Coordinates belonging to each ship
    """
    size = len(board)                                                                                            # Gets the size of the game board

    while True:                                                                                                  # Retries the full placement if there is no room
        init_board(board)                                                                                        # Clears the board before placing ships
        ships = []                                                                                               # Stores each ship's coordinates
        all_placed = True                                                                                        # Assumes every ship can be placed

        for ship_length in ship_sizes:                                                                           # Iterates through each ship size
            placed = False                                                                                       # Tracks whether the current ship was placed

            for attempt in range(200):                                                                           # Limits attempts so a blocked ship cannot loop forever
                direction = random.choice(["H", "V"])                                                            # Randomly chooses horizontal or vertical

                if direction == "H":                                                                             # Checks if the ship is horizontal
                    row = random.randint(0, size - 1)                                                            # Selects a random row
                    col = random.randint(0, size - ship_length)                                                  # Selects a valid starting column

                    cells = []                                                                                   # Creates a list for the ship's spaces

                    for i in range(ship_length):                                                                 # Iterates through the length of the ship
                        cells.append((row, col + i))                                                             # Adds each horizontal position

                else:                                                                                            # If the ship is vertical
                    row = random.randint(0, size - ship_length)                                                  # Selects a valid starting row
                    col = random.randint(0, size - 1)                                                            # Selects a random column

                    cells = []                                                                                   # Creates a list for the ship's spaces

                    for i in range(ship_length):                                                                 # Iterates through the length of the ship
                        cells.append((row + i, col))                                                             # Adds each vertical position

                valid = True                                                                                     # Assumes the selected position is valid

                for r, c in cells:                                                                               # Checks every space the ship will occupy
                    if board[r][c] != " ":                                                                       # Checks if another ship occupies the space
                        valid = False                                                                            # Marks the position as invalid
                        break                                                                                    # Stops checking the remaining spaces

                if valid:                                                                                        # Checks if the entire ship fits
                    for r, c in cells:                                                                           # Iterates through all valid ship spaces
                        board[r][c] = "S"                                                                        # Places the ship on the board
                    ships.append(cells)                                                                          # Remembers which spaces belong to this ship
                    placed = True                                                                                # Marks this ship as placed
                    break                                                                                        # Moves on to the next ship

            if not placed:                                                                                       # Checks if a ship could not fit
                all_placed = False                                                                               # Marks this placement attempt as failed
                break                                                                                            # Starts the board placement over

        if all_placed:                                                                                           # Checks whether every ship was placed
            return ships                                                                                         # Returns the ship coordinates

def is_valid_cell(row, col, size):
    """
    Description: Checks whether the selected row and column are
                 within the boundaries of the game board.
    Parameters:  row (int) - selected row index
                 col (int) - selected column index
                 size (int) - size of the game board
    Returns:     True if valid, otherwise False
    """
    return 0 <= row < size and 0 <= col < size                                                                   # Returns True if the row and column are within the board boundaries

def display_board(board, reveal_dots=False):
    """
    Description: Prints the current board state in a clean, readable
                 grid format with row and column labels. Hidden dots
                 are only displayed when reveal_dots is True.
    Parameters:  board (list) - 2D list representing the game board
                 reveal_dots - whether to display hidden dots
    Returns:     nothing
    """
    size = len(board)                                                                                            # Gets the size of the game board
    col_headers = "    " + "   ".join(str(i + 1) for i in range(size))                                           # Creates the column headers
    print("\n" + col_headers)                                                                                    # Puts column headers on the columns

    divider = "   " + "-" * (size * 4 - 1)                                                                       # Creates the row divider

    for r in range(size):                                                                                        # Iterates through each row
        display_row = []                                                                                         # Sets the row display to an empty list

        for c in range(size):                                                                                    # For column in the range of size
            cell = board[r][c]                                                                                   # Gets the current cell value

            if cell == "S" and not reveal_dots:                                                                  # Hides ships when reveal_dots is False
                cell = " "                                                                                       # Hides the dot
            elif cell == "X":                                                                                    # Checks if the cell contains a hit
                cell = "\033[31mX\033[0m"                                                                        # Red for hits
            elif cell == "O":                                                                                    # Checks if the cell contains a miss
                cell = "\033[90mO\033[0m"                                                                        # Grey for misses

            display_row.append(cell)

        row_str = f"{r + 1}   " + " | ".join(display_row)                                                        # Displays the row number and cells separated by pipes
        print(row_str)                                                                                           # Prints the formatted row string

        if r < size - 1:                                                                                         # Checks if this is not the last row
            print(divider)                                                                                       # Prints the divider between rows
    print()                                                                                                      # Prints a blank line after the board

def get_player_move(board, player):
    """
    Description: Prompts the current player for row and column inputs
                 and validates integer type, range, and whether the
                 selected cell has already been fired upon.
    Parameters:  board (list) - 2D list representing the game board
                 player (int) - active player number
    Returns:     Zero-based index (row_index, col_index)
    """
    size = len(board)                                                                                            # Gets the size of the board

    while True:                                                                                                  # Continuously prompts the player for input until a valid move is made
        try:                                                                                                     # Attempts to get valid input from the player
            row_input = input(f"Player {player}, enter row (1-{size}): ").strip()                                # Tells player the size they can pick a row within
            col_input = input(f"Player {player}, enter column (1-{size}): ").strip()                             # Tells player the size they can pick a column within

            row = int(row_input) - 1                                                                             # Removes 1 from row input
            col = int(col_input) - 1                                                                             # Removes 1 from column input

            if not is_valid_cell(row, col, size):                                                                # If the cell is not valid
                print(f"\033[31mInvalid range! Row and column must be between 1 and {size}.\033[0m\n")           # Invalid range (as told to the user)
                continue
                                                                                                                 
            if board[row][col] == "X" or board[row][col] == "O":                                                 # If the spot is taken
                print("\033[31mThat cell has already been shot! Choose another space.\033[0m\n")                 # Spot already taken (as told to the user)
                continue

            return row, col                                                                                      # Returns the selected row and column

        except ValueError:                                                                                       # Doesn't work if input is not valid 
            print(f"\033[31mInvalid input! Please enter whole numbers (1-{size}).\033[0m\n")                     # Invalid string (as told to the user)

def fire_shot(board, row, col, ships):
    """
    Description: Fires at the selected cell and updates the board
                 with X for a hit or O for a miss, checking for sunk ships.
    Parameters:  board (list) - 2D list representing the game board
                 row (int) - selected row index
                 col (int) - selected column index
                 ships (list) - coordinates of all ships
    Returns:     "Hit", "miss", or "kaboom" when a ship is sunk
    """
    if board[row][col] == "S":                                                                                   # If the tile is a ship
        board[row][col] = "X"                                                                                    # Hit

        for ship in ships:                                                                                       # Checks each ship on the board
            if (row, col) in ship:                                                                               # Finds the ship that was just hit
                sunk = True                                                                                      # Assumes all its spaces have been hit
                for r, c in ship:                                                                                # Checks every space belonging to that ship
                    if board[r][c] != "X":                                                                       # Checks if there are still unhit spaces
                        sunk = False                                                                             # The ship has not been sunk yet
                        break                                                                                    # Stops checking this ship
                if sunk:                                                                                         # Checks if the entire ship has been hit
                    return "kaboom"                                                                              # Reports that the ship was sunk
                break                                                                                            # Stops searching the other ships

        return "hit"                                                                                             # Reports a regular hit

    board[row][col] = "O"                                                                                        # Miss
    return "miss"                                                                                                # Reports a missed shot

def print_status(turns_left, dots_left):
    """
    Description: Displays the number of turns remaining and the
                 number of hidden dots that have not been hit.
    Parameters:  turns_left (int) - remaining player turns
                 dots_left (int) - number of dots not yet found
    Returns:     nothing
    """
    print(f"Turns Remaining: {turns_left}")                                                                      # Tells the turns remaining
    print(f"Dots Remaining: {dots_left}\n")                                                                      # Tells the dots remaining

def display_board(board, reveal_dots=False):
    """
    Description: Prints the current board state in a clean, readable
                 grid format with row and column labels. Hidden dots
                 are only displayed when reveal_dots is True.
    Parameters:  board (list) - 2D list representing the game board
                 reveal_dots (bool) - whether to display hidden dots
    Returns:     nothing
    """
    size = len(board)                                                                                            # Gets the size of the game board
    col_headers = "    " + "   ".join(str(i + 1) for i in range(size))                                           # Creates the column headers
    print("\n" + col_headers)                                                                                    # Puts column headers on the columns

    divider = "   " + "-" * (size * 4 - 1)                                                                       # Creates the row divider

    for r in range(size):                                                                                        # Iterates through each row
        display_row = []                                                                                         # Sets the row display to an empty list

        for c in range(size):                                                                                    # For column in the range of size
            cell = board[r][c]                                                                                   # Gets the current cell value

            if cell == "S" and not reveal_dots:                                                                  # Hides ships when reveal_dots is False
                cell = " "                                                                                       # Hides the dot
            elif cell == "X":                                                                                    # Checks if the cell contains a hit
                cell = "\033[31mX\033[0m"                                                                        # Red for hits
            elif cell == "O":                                                                                    # Checks if the cell contains a miss
                cell = "\033[90mO\033[0m"                                                                        # Grey for misses

            display_row.append(cell)

        row_str = f"{r + 1}   " + " | ".join(display_row)                                                        # Displays the row number and cells separated by pipes
        print(row_str)                                                                                           # Prints the formatted row string

        if r < size - 1:                                                                                         # Checks if this is not the last row
            print(divider)                                                                                       # Prints the divider between rows
    print()                                                                                                      # Prints a blank line after the board

def print_status(turns_left, dots_left):
    """
    Description: Displays the number of turns remaining and the
                 number of hidden dots that have not been hit.
    Parameters:  turns_left (int) - remaining player turns
                 dots_left (int) - number of dots not yet found
    Returns:     nothing
    """
    print(f"Turns Remaining: {turns_left}")                                                                      # Tells the turns remaining
    print(f"Dots Remaining: {dots_left}\n")                                                                      # Tells the dots remaining

def play_sound(result):
    """
    Description: Plays different sounds for a hit, a miss, and kaboom.
    Parameters:  result (str) - result of the player's shot
    Returns:     nothing
    """
    try:                                                                                                         # Attempts to load pygame for WAV sound effects

        pygame.mixer.init()                                                                                      # Initializes the pygame audio mixer
        missile_sound = pygame.mixer.Sound("missile.wav")                                                        # Loads the VLS booster missile sound
        explosion_sound = pygame.mixer.Sound("explosion.wav")                                                    # Loads the hit explosion sound
        splash_sound = pygame.mixer.Sound("splash.wav")                                                          # Loads the miss water splash sound
        use_pygame = True                                                                                        # Marks custom WAV sounds as ready
    except Exception:                                                                                            # Falls back if pygame or WAV files are missing
        use_pygame = False                                                                                       # Disables pygame audio
    if use_pygame:                                                                                               # Checks if pygame WAV sounds are loaded
        if result == "hit":                                                                                      # Plays an explosion for a hit
            explosion_sound.play()                                                                               # Hit explosion sound
        elif result == "miss":                                                                                   # Plays a water splash for a miss
            splash_sound.play()                                                                                  # Miss splash sound
        elif result == "kaboom":                                                                                 # Plays double explosion for a sunk ship
            explosion_sound.play()                                                                               # First kaboom explosion
            time.sleep(0.35)                                                                                     # Short delay before second blast
            explosion_sound.play()                                                                               # Second kaboom explosion
    elif winsound is not None:                                                                                   # Checks if Windows sound is available
        if result == "hit":                                                                                      # Plays a high beep for a hit
            winsound.Beep(800, 150)                                                                              # Hit sound
        elif result == "miss":                                                                                   # Plays a low beep for a miss
            winsound.Beep(300, 250)                                                                              # Miss sound
        elif result == "kaboom":                                                                                 # Plays three descending beeps for a sunk ship
            winsound.Beep(1000, 100)                                                                             # First kaboom sound
            winsound.Beep(700, 100)                                                                              # Second kaboom sound
            winsound.Beep(400, 300)                                                                              # Final kaboom sound
    else:                                                                                                        # Uses the terminal sound on other computers
        print("\a", end="", flush=True)                                                                          # Attempts to make the terminal beep

def report_result(result):
    """
    Description: Displays whether the player's shot successfully
                 hit a hidden ship, sunk a ship, or missed.
    Parameters:  result (str) - result of the player's shot
    Returns:     nothing
    """
    try:                                                                                                         # Attempts to load pygame for WAV sound effects

        pygame.mixer.init()                                                                                      # Initializes the pygame audio mixer
        missile_sound = pygame.mixer.Sound("missile.wav")                                                        # Loads the VLS booster missile sound
        explosion_sound = pygame.mixer.Sound("explosion.wav")                                                    # Loads the hit explosion sound
        splash_sound = pygame.mixer.Sound("splash.wav")                                                          # Loads the miss water splash sound
        use_pygame = True                                                                                        # Marks custom WAV sounds as ready
    except Exception:                                                                                            # Falls back if pygame or WAV files are missing
        use_pygame = False                                                                                       # Disables pygame audio    
    if use_pygame:                                                                                               # Plays the missile launch before revealing result
        missile_sound.play()                                                                                     # Launches VLS booster missile sound
        time.sleep(0.95)                                                                                         # Waits for missile flight before impact

    play_sound(result)                                                                                           # Plays the matching impact sound effect

    if result == "hit":                                                                                          # If the user hit
        print("\033[32mHIT! You hit a ship!\033[0m\n")                                                           # User information "HIT"
    elif result == "kaboom":                                                                                     # If the user sank an entire ship
        print("\033[32mKABOOM! You sunk a ship!\033[0m\n")                                                       # User information "KABOOM"
    else:                                                                                                        # If the user missed
        print("\033[36mMISS! No ship was found.\033[0m\n")                                                       # User information "MISS"

def count_dots_left(board):
    """
    Description: Counts the number of hidden dots remaining on
                 the board that have not been hit.
    Parameters:  board (list) - 2D list representing the game board
    Returns:     Number of remaining hidden dots
    """
    count = 0                                                                                                    # Initializes the count of remaining dots

    for row in board:                                                                                            # For each row on the board
        for cell in row:                                                                                         # For each cell in each row on the board
            if cell == "S":                                                                                      # If it is a ship
                count += 1                                                                                       # Counter for dots remaining

    return count

def is_game_over(turns_left, dots_left):
    """
    Description: Determines whether the game has ended because
                 all dots have been found or no turns remain.
    Parameters:  turns_left (int) - remaining player turns
                 dots_left (int) - number of dots not yet found
    Returns:     True if the game is over, otherwise False
    """
    if turns_left == 0 or dots_left == 0:                                                                        # If you have no turns left or all the ship spaces have been found
        return True                                                                                              # Sets the function to true so it is shown that the game is over

    return False                                                                                                 # Reset / ability to continue

def play_game():
    """
    Description: Main game control loop that initializes the board,
                 places hidden ships, manages turns, checks shots,
                 and determines whether the player wins or loses.
    Parameters:  none
    Returns:     nothing
    """
    board_size, num_dots = get_custom_settings()                                                                 # Gets the custom board size and ship spaces
    ship_sizes = make_ship_sizes(num_dots)                                                                       # Makes ships that add up to the selected total
    max_turns = 10                                                                                               # Max turns value

    board = [[" " for _ in range(board_size)] for _ in range(board_size)]                                        # Board size and creation

    init_board(board)                                                                                            # Initial board
    ships = place_ships(board, ship_sizes)                                                                       # Places ships and stores their positions

    turns_left = max_turns                                                                                       # Sets the max turns and turns left equal
    dots_left = count_dots_left(board)                                                                           # Counts the remaining ship spaces on the board

    print("\nWelcome to Battleship!")                                                                            # UI
    print(f"You have {max_turns} turns to find {len(ship_sizes)} hidden ships!")                                 # UI
    print(f"Ship Sizes: {ship_sizes}")                                                                           # Displays the sizes of the ships
    print(f"Total Ship Spaces: {sum(ship_sizes)}")                                                               # Displays the total number of ship spaces
    print("X = Hit | O = Miss\n")                                                                                # UI

    while not is_game_over(turns_left, dots_left):                                                               # While turns are remaining and ship spaces are remaining
        display_board(board)                                                                                     # Displays board
        print_status(turns_left, dots_left)                                                                      # Gives turns left and ship spaces left

        row, col = get_player_move(board, 1)                                                                     # Get the player's selected coordinates

        result = fire_shot(board, row, col, ships)                                                               # Fire shot and check if a ship was sunk

        report_result(result)                                                                                    # Reports the result of the shot whether it hit or missed

        turns_left -= 1                                                                                          # Update turns
        dots_left = count_dots_left(board)                                                                       # Updates the remaining ship spaces

    display_board(board, True)                                                                                   # Reveal the final board

    if dots_left == 0:                                                                                           # If you win
        print("\033[32mYou win! You found all the ship spaces!\033[0m")                                          # UI - tells user they won
    else:                                                                                                        # If you lose
        print("\033[31mGame over! You ran out of turns.\033[0m")                                                 # UI - tells user they lost

while True:                                                                                                      # Keeps the game running until the player chooses not to play again
    play_game()                                                                                                  # Runs a full game of Battleship

    while True:                                                                                                  # Validates whether the player wants to play again
        play_again = input("\nWould you like to play again? (y/n): ").strip().lower()                            # Asks the player if they want another game

        if play_again == "y":                                                                                    # Restarts the game if the player enters y
            break                                                                                                # Exits the validation loop to start a new game
        elif play_again == "n":                                                                                  # Ends the program if the player enters n
            print("Thanks for playing!")                                                                         # UI - thanks the player for playing
            break                                                                                                # Exits the validation loop
        else:                                                                                                    # Catches any invalid answer
            print("\nInvalid response, try again.")                                                                # UI - tells user they gave an incorrect input

    if play_again == "n":                                                                                        # Checks if the player chose to quit
        break                                                                                                    # Ends the first loop if the second loop is broken to end entire code
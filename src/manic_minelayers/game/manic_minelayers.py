class ManicMinelayers:
    """Game engine for Manic Minelayers.

    The board is a grid of `rows` x `cols` cells stored as a list of rows
    (`board[row][col]`). Each cell contains one of the values below:
        EMPTY  ( 0) : free cell, a pawn can go there
        MARK   (-1) : cell left by a pawn, nobody can go there anymore
        PLAYER_1 (1) / PLAYER_2 (2) : cell currently occupied by that pawn

    The pawn positions are also kept in a dictionary so that they can be
    found in constant time. A move is always a tuple (row, col):
        - during the placement phase it is the cell where the pawn is placed
          (first column for player 1, last column for player 2);
        - afterwards it is the destination cell of the knight move.

    Player 1 always starts. Every played move is stored in a history so that
    it can be cancelled with `undo()` (useful for MinMax).
    """

    EMPTY = 0
    MARK = -1
    PLAYER_1 = 1
    PLAYER_2 = 2

    # Knight moves: two cells in one direction and one cell orthogonally.
    KNIGHT_MOVES = (
        (-2, -1), (-2, 1), (2, -1), (2, 1),
        (-1, -2), (-1, 2), (1, -2), (1, 2),
    )

    def __init__(self, rows=5, cols=10):
        if rows < 1 or cols < 2:
            raise ValueError("The board needs at least 1 row and 2 columns.")
        self.__rows = rows
        self.__cols = cols
        self.__board = [[self.EMPTY] * cols for _ in range(rows)]
        self.__positions = {self.PLAYER_1: None, self.PLAYER_2: None}
        self.__current_player = self.PLAYER_1
        self.__over = False
        self.__winner = None
        # Each entry: (player, previous position, new position).
        self.__history = []

    # ------------------------------------------------------------------
    # Read-only access to the state
    # ------------------------------------------------------------------

    @property
    def rows(self):
        return self.__rows

    @property
    def cols(self):
        return self.__cols

    @property
    def current_player(self):
        return self.__current_player

    @property
    def winner(self):
        """Winning player (1 or 2), or None if the game is not over or is a draw."""
        return self.__winner

    @property
    def move_count(self):
        """Number of moves played so far (placements included)."""
        return len(self.__history)

    @property
    def last_move(self):
        """Last move played as (player, from, to), or None."""
        return self.__history[-1] if self.__history else None

    @staticmethod
    def opponent(player):
        """Return the other player."""
        return ManicMinelayers.PLAYER_2 if player == ManicMinelayers.PLAYER_1 else ManicMinelayers.PLAYER_1

    def is_over(self):
        return self.__over

    def is_draw(self):
        return self.__over and self.__winner is None

    def is_inside(self, row, col):
        return 0 <= row < self.__rows and 0 <= col < self.__cols

    def cell(self, row, col):
        """Return the value of a cell (EMPTY, MARK, PLAYER_1 or PLAYER_2)."""
        if not self.is_inside(row, col):
            raise ValueError("Position given is out of bounds.")
        return self.__board[row][col]

    def is_empty(self, row, col):
        return self.is_inside(row, col) and self.__board[row][col] == self.EMPTY

    def board(self):
        """Return a copy of the board as a tuple of tuples (cannot modify the game)."""
        return tuple(tuple(row) for row in self.__board)

    def position(self, player):
        """Return the (row, col) of the player's pawn, or None if not placed yet."""
        return self.__positions[player]

    def start_column(self, player):
        """Column where the player has to place their pawn."""
        return 0 if player == self.PLAYER_1 else self.__cols - 1

    def is_placement_phase(self):
        """True while the current player has not placed their pawn yet."""
        return self.__positions[self.__current_player] is None

    def state_key(self):
        """Hashable representation of the state (for transposition tables, MCTS...)."""
        return (self.board(), self.__current_player)

    # ------------------------------------------------------------------
    # Moves
    # ------------------------------------------------------------------

    def available_moves(self, player):
        """List of the moves the given player could play from the current board.

        This does not depend on whose turn it is, which makes it usable by
        heuristics (e.g. mobility of each player).
        """
        position = self.__positions[player]
        if position is None:
            col = self.start_column(player)
            return [(row, col) for row in range(self.__rows) if self.__board[row][col] == self.EMPTY]

        row, col = position
        moves = []
        for d_row, d_col in self.KNIGHT_MOVES:
            new_row, new_col = row + d_row, col + d_col
            if self.is_empty(new_row, new_col):
                moves.append((new_row, new_col))
        return moves

    def legal_moves(self):
        """List of the legal moves for the player whose turn it is."""
        if self.__over:
            return []
        return self.available_moves(self.__current_player)

    def is_legal(self, move):
        return tuple(move) in self.legal_moves()

    def play(self, move):
        """Play a move (row, col) for the current player."""
        move = tuple(move)
        if not self.is_legal(move):
            raise ValueError(f"Illegal move {move} for player {self.__current_player}.")

        player = self.__current_player
        previous = self.__positions[player]
        if previous is not None:
            self.__board[previous[0]][previous[1]] = self.MARK
        self.__board[move[0]][move[1]] = player
        self.__positions[player] = move
        self.__history.append((player, previous, move))

        self.__current_player = self.opponent(player)
        self.__update_status(player)

    def undo(self):
        """Cancel the last move played."""
        if not self.__history:
            raise ValueError("No move to undo.")
        player, previous, move = self.__history.pop()
        self.__board[move[0]][move[1]] = self.EMPTY
        if previous is not None:
            self.__board[previous[0]][previous[1]] = player
        self.__positions[player] = previous
        self.__current_player = player
        # The game could not be over before this move, otherwise it would not have been played.
        self.__over = False
        self.__winner = None

    def __update_status(self, last_player):
        """Check whether the move of `last_player` ended the game.

        The game ends as soon as the next player cannot move. The last player
        wins if they can still move, otherwise it is a draw.
        """
        next_player = self.opponent(last_player)
        if self.__positions[next_player] is None:
            # Next player still has to place their pawn: always possible.
            return
        if not self.available_moves(next_player):
            self.__over = True
            self.__winner = last_player if self.available_moves(last_player) else None

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------

    def copy(self):
        """Return an independent copy of the game (given to the players)."""
        clone = ManicMinelayers.__new__(ManicMinelayers)
        clone.__rows = self.__rows
        clone.__cols = self.__cols
        clone.__board = [row[:] for row in self.__board]
        clone.__positions = dict(self.__positions)
        clone.__current_player = self.__current_player
        clone.__over = self.__over
        clone.__winner = self.__winner
        clone.__history = list(self.__history)
        return clone

    def play_game(self, player1, player2, view=None):
        """Run a whole game between two players and return the winner (None if draw).

        Players must provide a `get_move(game)` method returning a move
        (row, col). They receive a copy of the game so that they cannot
        modify the real one. `view` is an optional graphical interface
        (see gui.BoardView); without it the game is played silently,
        which is what we want for the tournaments.
        """
        players = {self.PLAYER_1: player1, self.PLAYER_2: player2}
        if view is not None:
            view.display(self)

        while not self.__over:
            if view is not None and view.is_closed():
                return None
            move = players[self.__current_player].get_move(self.copy())
            if move is None:
                # The window was closed while a human was choosing a move.
                return None
            self.play(move)
            if view is not None:
                view.display(self)
                view.pause()

        if view is not None:
            view.show_result(self)
        return self.__winner

    def __str__(self):
        symbols = {self.EMPTY: ".", self.MARK: "x", self.PLAYER_1: "1", self.PLAYER_2: "2"}
        lines = [" ".join(symbols[value] for value in row) for row in self.__board]
        if self.__over:
            lines.append("Draw" if self.__winner is None else f"Player {self.__winner} wins")
        else:
            lines.append(f"Player {self.__current_player} to play")
        return "\n".join(lines)

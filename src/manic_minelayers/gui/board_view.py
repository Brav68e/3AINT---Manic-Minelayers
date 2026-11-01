import tkinter as tk


class BoardView:
    """Tkinter window displaying the state of a ManicMinelayers game.

    The view never modifies the game: it only reads it to draw it
    (`display`) and lets a human pick one of the legal moves with the
    mouse (`ask_move`, used by the Human player).
    """

    COLORS = {
        "background": "#f0f0f0",
        "empty": "#d9d9d9",
        "mark": "#555555",
        "cross": "#e04040",
        "highlight": "#ffe680",
        "last_move": "#9fd3ff",
        "grid": "#333333",
        1: "#2f6fdf",
        2: "#2fa84f",
    }
    PLAYER_NAMES = {1: "Joueur 1 (bleu)", 2: "Joueur 2 (vert)"}

    def __init__(self, cell_size=60, delay_ms=300, title="Manic Minelayers"):
        self.__cell_size = cell_size
        self.__delay_ms = delay_ms
        self.__closed = False
        self.__clicked = None
        self.__allowed_moves = []
        self.__canvas_size = None

        self.__root = tk.Tk()
        self.__root.title(title)
        self.__root.configure(background=self.COLORS["background"])
        self.__root.resizable(False, False)
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

        self.__status = tk.Label(
            self.__root,
            text="",
            font=("Arial", 14, "bold"),
            background=self.COLORS["background"],
        )
        self.__status.pack(pady=6)
        self.__canvas = tk.Canvas(self.__root, highlightthickness=0, background=self.COLORS["background"])
        self.__canvas.pack(padx=10, pady=(0, 10))
        self.__canvas.bind("<Button-1>", self.__on_click)

        # Used to wait (without freezing the window) for a click or a delay.
        self.__wait_var = tk.IntVar(self.__root, value=0)

    # ------------------------------------------------------------------
    # Window state
    # ------------------------------------------------------------------

    def is_closed(self):
        return self.__closed

    def close(self):
        if self.__closed:
            return
        self.__closed = True
        # Release a possible wait_variable before destroying the window.
        self.__wait_var.set(self.__wait_var.get() + 1)
        self.__root.destroy()

    def wait_close(self):
        """Keep the window open until the user closes it."""
        if not self.__closed:
            self.__root.mainloop()

    # ------------------------------------------------------------------
    # Drawing
    # ------------------------------------------------------------------

    def display(self, game, highlight=None):
        """Draw the board. `highlight` is a list of cells to emphasize (legal moves)."""
        if self.__closed:
            return
        size = self.__cell_size
        if self.__canvas_size != (game.get_rows(), game.get_cols()):
            self.__canvas_size = (game.get_rows(), game.get_cols())
            self.__canvas.configure(width=game.get_cols() * size + 1, height=game.get_rows() * size + 1)

        self.__canvas.delete("all")
        highlight = set(highlight or [])
        last = game.get_last_move()
        last_cells = set() if last is None else {last[2]} | ({last[1]} if last[1] is not None else set())

        for row in range(game.get_rows()):
            for col in range(game.get_cols()):
                self.__draw_cell(game, row, col, (row, col) in highlight, (row, col) in last_cells)

        self.__status.configure(text=self.__status_text(game))
        self.__root.update()

    def __draw_cell(self, game, row, col, highlighted, last_move):
        size = self.__cell_size
        left, top = col * size, row * size
        right, bottom = left + size, top + size
        value = game.cell(row, col)

        if value == game.MARK:
            fill = self.COLORS["mark"]
        elif highlighted:
            fill = self.COLORS["highlight"]
        elif last_move:
            fill = self.COLORS["last_move"]
        else:
            fill = self.COLORS["empty"]
        self.__canvas.create_rectangle(left, top, right, bottom, fill=fill, outline=self.COLORS["grid"])

        if value == game.MARK:
            self.__draw_cross(left, top, right, bottom)
        elif value in (game.PLAYER_1, game.PLAYER_2):
            self.__draw_pawn(left + size / 2, top + size / 2, value)
        elif highlighted:
            radius = size / 10
            cx, cy = left + size / 2, top + size / 2
            self.__canvas.create_oval(cx - radius, cy - radius, cx + radius, cy + radius, fill=self.COLORS["grid"], outline="")

    def __draw_cross(self, left, top, right, bottom):
        margin = self.__cell_size / 5
        self.__canvas.create_line(left + margin, top + margin, right - margin, bottom - margin, fill=self.COLORS["cross"], width=4)
        self.__canvas.create_line(right - margin, top + margin, left + margin, bottom - margin, fill=self.COLORS["cross"], width=4)

    def __draw_pawn(self, center_x, center_y, player):
        radius = self.__cell_size * 0.32
        self.__canvas.create_oval(
            center_x - radius, center_y - radius, center_x + radius, center_y + radius,
            fill=self.COLORS[player], outline="black", width=2,
        )
        self.__canvas.create_text(center_x, center_y, text=str(player), fill="white", font=("Arial", 14, "bold"))

    def __status_text(self, game):
        if game.is_over():
            if game.get_winner() is None:
                return "Match nul !"
            return f"{self.PLAYER_NAMES[game.get_winner()]} a gagné !"
        name = self.PLAYER_NAMES[game.get_current_player()]
        if game.is_placement_phase():
            return f"{name} : placez votre pion"
        return f"{name} : à vous de jouer"

    def show_result(self, game):
        self.display(game)

    def show_thinking(self, iterations):
        """Display MCTS progress in the status text."""
        if self.__closed:
            return
        self.__status.configure(text=f"MCTS réfléchit... {iterations} simulations")
        self.__root.update_idletasks()

    # ------------------------------------------------------------------
    # Interaction
    # ------------------------------------------------------------------

    def pause(self, delay_ms=None):
        """Wait a bit so that the moves of the bots can be followed on screen."""
        delay_ms = self.__delay_ms if delay_ms is None else delay_ms
        if self.__closed or delay_ms <= 0:
            return
        self.__root.after(delay_ms, lambda: self.__wait_var.set(self.__wait_var.get() + 1))
        self.__root.wait_variable(self.__wait_var)

    def ask_move(self, game):
        """Wait for the user to click on a legal cell and return it as (row, col).

        Returns None if the window is closed before a move is chosen.
        """
        if self.__closed:
            return None
        self.__allowed_moves = game.legal_moves()
        self.__clicked = None
        self.display(game, highlight=self.__allowed_moves)
        while self.__clicked is None and not self.__closed:
            self.__root.wait_variable(self.__wait_var)
        self.__allowed_moves = []
        return self.__clicked

    def __on_click(self, event):
        cell = (event.y // self.__cell_size, event.x // self.__cell_size)
        if cell in self.__allowed_moves:
            self.__clicked = cell
            self.__wait_var.set(self.__wait_var.get() + 1)

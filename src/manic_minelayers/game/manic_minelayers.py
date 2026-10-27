import tkinter as tk


class ManicMineLayers:
    def __init__(self, width=10, height=5):
        '''Board contain 0 for empty space, -1 for blocked space, 1 for player 1, 2 for player 2.'''
        self.board = [[0 for _ in range(height)] for _ in range(width)]

    def place_piece(self, x, y, piece):
        """Used to place the initial pieces on the board."""
        if 0 <= x < len(self.board) and 0 <= y < len(self.board[0]):
            self.board[x][y] = piece
        else:
            raise ValueError("Position given is out of bounds.")

    def move_piece(self, from_x, from_y, to_x, to_y):
        """Move a piece from one position to another on the board."""
        if (
            0 <= from_x < len(self.board)
            and 0 <= from_y < len(self.board[0])
            and 0 <= to_x < len(self.board)
            and 0 <= to_y < len(self.board[0])
        ):
            piece = self.board[from_x][from_y]
            if piece == 0 or piece == -1:
                raise ValueError("No piece at the source position to move.")
            self.board[to_x][to_y] = piece
            self.board[from_x][from_y] = -1
        else:
            raise ValueError("Position given is out of bounds.")

    def available_moves(self, x, y):
        """Return a list of available moves for a piece at position (x, y)."""
        if not (0 <= x < len(self.board) and 0 <= y < len(self.board[0])):
            raise ValueError("Position given is out of bounds.")

        piece = self.board[x][y]
        if piece == 0 or piece == -1:
            return []

        moves = []
        # Moves likes a horse in chess: two steps in one direction and one step perpendicular
        directions = [(-2, -1), (-2, 1), (2, -1), (2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2)]
        for dx, dy in directions:
            new_x, new_y = x + dx, y + dy
            if (
                0 <= new_x < len(self.board)
                and 0 <= new_y < len(self.board[0])
                and self.board[new_x][new_y] == 0
            ):
                moves.append((new_x, new_y))
        return moves


    # From this point, the code is for displaying the board using Tkinter. A mettre dans --> board_view.py


    def draw_cross(self, canvas, left, top, right, bottom):
        """Draw a red cross in a blocked cell."""
        margin = 12
        canvas.create_line(
            left + margin,
            top + margin,
            right - margin,
            bottom - margin,
            fill="red",
            width=4,
        )
        canvas.create_line(
            right - margin,
            top + margin,
            left + margin,
            bottom - margin,
            fill="red",
            width=4,
        )

    def draw_piece(self, canvas, center_x, center_y, piece):
        """Draw a piece using one of the two player colors."""
        colors = {
            1: "blue",
            2: "green",
        }
        color = colors.get(piece)
        if color is None:
            return

        radius = 16
        canvas.create_oval(
            center_x - radius,
            center_y - radius,
            center_x + radius,
            center_y + radius,
            fill=color,
            outline="black",
        )

    def draw_cell(self, canvas, x, y, cell_size):
        """Draw one board cell and its content."""
        left = x * cell_size
        top = y * cell_size
        right = left + cell_size
        bottom = top + cell_size

        canvas.create_rectangle(
            left,
            top,
            right,
            bottom,
            fill="lightgray",
            outline="black",
        )

        value = self.board[x][y]
        if value == -1:
            self.draw_cross(canvas, left, top, right, bottom)
        elif value != 0:
            self.draw_piece(
                canvas,
                left + cell_size / 2,
                top + cell_size / 2,
                value,
            )

    def display_board(self):
        """Affiche le contenu du plateau dans une fenêtre Tkinter."""
        window = tk.Tk()
        window.title("Manic Mine Layers")

        cell_size = 60
        width = len(self.board)
        height = len(self.board[0]) if self.board else 0
        canvas = tk.Canvas(
            window,
            width=width * cell_size,
            height=height * cell_size,
            background="white",
        )
        canvas.pack()

        for x in range(len(self.board)):
            for y in range(len(self.board[x])):
                self.draw_cell(canvas, x, y, cell_size)

        window.mainloop()




if __name__ == "__main__":
    game = ManicMineLayers()
    game.display_board()
"""
Module 2 - Sudoku Puzzle Solver (AL-2002 Project 2026)
Implements AC-3 and Backtracking algorithms to solve Sudoku puzzles.
Features: Tkinter GUI, difficulty levels (Easy/Medium/Hard),
          4 puzzles per level, hint system, and solve-time display.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import time
import copy

# ──────────────────────────────────────────────
# DATASET: 0 = empty cell
# ──────────────────────────────────────────────
PUZZLES = {
    "Easy": [
        # Puzzle 1
        [[0,7,0,3,5,0,8,0,0],[0,3,8,7,1,4,0,6,9],[6,4,5,0,0,0,7,1,3],
         [5,8,0,1,0,0,4,0,0],[0,0,2,0,0,9,3,0,7],[3,9,0,4,7,8,2,5,0],
         [9,5,0,2,4,0,0,0,0],[0,6,0,8,9,5,0,0,2],[8,2,0,6,3,7,0,0,5]],
        # Puzzle 2
        [[0,7,1,0,8,0,0,3,0],[3,0,9,6,5,7,0,1,0],[0,0,2,0,1,9,6,8,0],
         [0,6,0,2,3,5,8,0,1],[0,2,3,0,9,0,7,5,0],[0,0,8,0,0,6,3,9,2],
         [8,0,6,0,0,3,0,2,5],[7,3,5,0,0,4,9,0,0],[2,9,4,5,0,8,0,7,3]],
        # Puzzle 3
        [[7,6,1,9,3,4,0,0,2],[5,0,0,8,2,1,0,6,0],[0,0,2,6,7,0,0,1,4],
         [0,1,0,3,0,6,0,0,0],[9,3,0,0,0,7,0,8,5],[0,5,7,2,8,9,0,3,0],
         [0,2,9,5,0,8,4,0,0],[0,0,5,7,9,3,0,2,6],[6,7,3,4,0,2,0,9,0]],
        # Puzzle 4
        [[1,0,0,0,0,0,3,5,6],[9,0,0,4,3,5,1,2,0],[0,0,0,1,2,0,0,0,4],
         [8,2,7,3,6,0,0,0,1],[0,0,1,0,5,0,0,6,0],[0,3,6,0,1,9,8,4,0],
         [0,5,4,2,9,3,6,0,8],[0,0,9,6,8,7,4,3,0],[6,8,3,5,4,0,2,7,9]],
    ],
    "Medium": [
        [[2,7,3,0,0,0,0,8,5],[0,0,1,8,0,0,0,7,0],[5,0,0,0,0,0,0,0,1],
         [0,0,0,0,8,9,0,4,0],[0,0,8,0,6,5,0,3,7],[4,0,7,0,0,2,8,5,0],
         [3,5,0,0,7,0,0,2,4],[0,0,0,0,0,0,7,0,0],[7,0,0,9,0,3,0,6,8]],
        [[3,5,6,0,8,0,9,0,1],[2,0,0,1,0,3,7,5,6],[9,1,7,0,0,0,0,0,8],
         [4,8,0,6,0,0,3,0,0],[0,0,0,8,3,0,1,0,0],[0,3,0,0,0,2,6,8,5],
         [5,6,4,0,0,9,8,0,0],[0,0,0,0,0,0,0,0,0],[0,0,0,4,0,0,0,0,7]],
        [[9,6,2,0,4,0,0,7,0],[7,0,0,1,0,0,0,2,0],[3,5,1,8,0,2,9,6,4],
         [0,0,3,7,8,4,0,1,0],[8,1,0,0,0,6,0,0,7],[0,0,7,0,0,5,0,8,2],
         [0,0,0,9,0,0,0,4,0],[4,0,0,0,0,0,0,0,5],[0,7,5,0,0,0,0,0,0]],
        [[5,0,0,0,0,0,7,8,0],[0,0,0,8,0,0,0,1,0],[0,3,7,0,1,0,9,0,0],
         [0,0,0,1,0,0,6,0,8],[9,8,0,3,2,6,0,0,0],[0,0,3,0,0,0,0,9,0],
         [3,0,0,0,6,4,0,5,9],[0,7,9,2,5,0,3,4,0],[6,0,4,9,3,0,0,2,0]],
    ],
    "Hard": [
        [[7,0,0,0,0,5,0,0,0],[0,0,0,1,0,4,6,5,0],[0,0,0,0,6,0,3,0,1],
         [3,0,6,4,0,0,0,0,0],[0,4,8,0,0,0,1,0,9],[9,0,0,0,7,0,4,6,0],
         [0,0,0,0,3,0,0,0,2],[5,0,0,0,0,0,9,0,0],[0,8,0,4,0,5,0,0,0]],
        [[0,0,9,0,0,0,3,0,0],[0,0,1,0,0,4,9,6,0],[0,6,0,0,8,0,0,0,4],
         [8,0,6,4,5,3,0,9,0],[0,0,0,0,0,0,0,8,0],[5,0,0,0,6,0,0,3,0],
         [6,0,2,0,4,0,0,0,0],[0,0,3,5,0,0,0,0,0],[0,0,0,0,2,0,0,0,0]],
        [[8,0,0,0,0,0,0,0,3],[0,3,0,0,4,7,0,0,0],[0,2,0,0,0,0,0,0,0],
         [0,1,5,8,0,9,7,0,0],[3,0,0,0,0,8,5,1,0],[0,5,0,0,0,0,0,0,4],
         [9,0,0,0,7,0,0,0,0],[0,0,4,0,6,2,0,0,0],[0,0,8,0,0,6,4,9,0]],
        [[5,7,9,0,0,2,8,0,0],[2,0,0,8,0,0,7,0,9],[0,0,8,0,0,0,2,6,0],
         [0,0,7,0,0,0,0,0,6],[0,5,4,0,9,6,0,0,0],[0,1,0,0,7,0,0,0,0],
         [0,6,0,7,2,0,4,0,0],[0,0,3,6,0,0,0,0,7],[0,2,0,4,0,0,6,0,0]],
    ],
}

# ──────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────

def get_peers(r, c):
    """Return all (row,col) peers of cell (r,c): same row, col, and 3x3 box."""
    peers = set()
    for i in range(9):
        peers.add((r, i))
        peers.add((i, c))
    br, bc = (r // 3) * 3, (c // 3) * 3
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            peers.add((i, j))
    peers.discard((r, c))
    return peers

def board_to_domains(board):
    """Convert a board (9x9 list) into a domains dict {(r,c): set of valid values}."""
    domains = {}
    for r in range(9):
        for c in range(9):
            if board[r][c] != 0:
                domains[(r, c)] = {board[r][c]}
            else:
                used = {board[pr][pc] for pr, pc in get_peers(r, c) if board[pr][pc] != 0}
                domains[(r, c)] = set(range(1, 10)) - used
    return domains

# ──────────────────────────────────────────────
# AC-3 ALGORITHM
# ──────────────────────────────────────────────

def revise(domains, xi, xj):
    """Remove values from domains[xi] that have no support in domains[xj]. Returns True if revised."""
    revised = False
    for val in list(domains[xi]):
        if domains[xj] == {val}:          # only support would violate constraint
            domains[xi].discard(val)
            revised = True
    return revised

def ac3(domains):
    """Run AC-3 on the domains dict. Returns False if inconsistency found."""
    queue = [(xi, xj) for xi in domains for xj in get_peers(*xi)]
    while queue:
        xi, xj = queue.pop(0)
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False
            for xk in get_peers(*xi) - {xj}:
                queue.append((xk, xi))
    return True

def solve_ac3(board):
    """Solve board using AC-3. Returns solved board or None."""
    domains = board_to_domains(board)
    if not ac3(domains):
        return None
    result = [row[:] for row in board]
    for (r, c), vals in domains.items():
        if len(vals) == 1:
            result[r][c] = next(iter(vals))
        elif len(vals) == 0:
            return None
    # If not fully solved, fall back to backtracking on reduced domains
    if any(result[r][c] == 0 for r in range(9) for c in range(9)):
        return solve_backtrack(result)
    return result

# ──────────────────────────────────────────────
# BACKTRACKING ALGORITHM
# ──────────────────────────────────────────────

def is_valid(board, r, c, val):
    """Check if placing val at (r,c) is valid."""
    if val in board[r]:
        return False
    if val in [board[i][c] for i in range(9)]:
        return False
    br, bc = (r // 3) * 3, (c // 3) * 3
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            if board[i][j] == val:
                return False
    return True

def solve_backtrack(board):
    """Solve board using backtracking. Returns solved board or None."""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                for val in range(1, 10):
                    if is_valid(board, r, c, val):
                        board[r][c] = val
                        result = solve_backtrack(board)
                        if result:
                            return result
                        board[r][c] = 0
                return None
    return board

# ──────────────────────────────────────────────
# TKINTER GUI
# ──────────────────────────────────────────────

class SudokuApp(tk.Tk):
    """Main Sudoku GUI application."""

    def __init__(self):
        super().__init__()
        self.title("Sudoku Solver - AL-2002")
        self.resizable(False, False)

        self.difficulty = tk.StringVar(value="Easy")
        self.puzzle_num  = tk.IntVar(value=1)
        self.algorithm   = tk.StringVar(value="Backtracking")

        self.cells = {}        # (r,c) -> Entry widget
        self.original = []     # original puzzle grid
        self.solution = []     # solved grid (for hints)

        self._build_ui()
        self._load_puzzle()

    # ── UI Construction ──────────────────────

    def _build_ui(self):
        """Build the full GUI layout."""
        ctrl = tk.Frame(self, padx=8, pady=8)
        ctrl.grid(row=0, column=0, sticky="ns")

        tk.Label(ctrl, text="Difficulty").pack(anchor="w")
        for d in ("Easy", "Medium", "Hard"):
            tk.Radiobutton(ctrl, text=d, variable=self.difficulty,
                           value=d, command=self._load_puzzle).pack(anchor="w")

        tk.Label(ctrl, text="\nPuzzle #").pack(anchor="w")
        for i in range(1, 5):
            tk.Radiobutton(ctrl, text=f"Puzzle {i}", variable=self.puzzle_num,
                           value=i, command=self._load_puzzle).pack(anchor="w")

        tk.Label(ctrl, text="\nAlgorithm").pack(anchor="w")
        for alg in ("Backtracking", "AC-3"):
            tk.Radiobutton(ctrl, text=alg, variable=self.algorithm, value=alg).pack(anchor="w")

        tk.Button(ctrl, text="Solve",  width=12, command=self._solve,  bg="#4CAF50", fg="white").pack(pady=(12,2))
        tk.Button(ctrl, text="Hint",   width=12, command=self._hint,   bg="#2196F3", fg="white").pack(pady=2)
        tk.Button(ctrl, text="Reset",  width=12, command=self._load_puzzle, bg="#FF9800", fg="white").pack(pady=2)

        self.time_label = tk.Label(ctrl, text="Time: -", font=("Arial", 9))
        self.time_label.pack(pady=(10, 0))

        # Grid frame
        grid_frame = tk.Frame(self, bd=2, relief="solid")
        grid_frame.grid(row=0, column=1, padx=10, pady=10)

        for r in range(9):
            for c in range(9):
                padx = (0, 3 if c in (2, 5) else 0)
                pady = (0, 3 if r in (2, 5) else 0)
                entry = tk.Entry(grid_frame, width=2, font=("Arial", 16, "bold"),
                                 justify="center", bd=1, relief="solid")
                entry.grid(row=r, column=c, padx=padx, pady=pady, ipadx=4, ipady=4)
                self.cells[(r, c)] = entry

    # ── Puzzle Loading ────────────────────────

    def _load_puzzle(self):
        """Load selected puzzle into grid."""
        diff = self.difficulty.get()
        idx  = self.puzzle_num.get() - 1
        self.original = copy.deepcopy(PUZZLES[diff][idx])
        self.solution = []

        for r in range(9):
            for c in range(9):
                entry = self.cells[(r, c)]
                entry.config(state="normal", fg="black", bg="white")
                entry.delete(0, tk.END)
                val = self.original[r][c]
                if val != 0:
                    entry.insert(0, str(val))
                    entry.config(state="disabled", fg="#333", bg="#e8e8e8")

        self.time_label.config(text="Time: -")

    # ── Solve ────────────────────────────────

    def _solve(self):
        """Solve using selected algorithm and display result."""
        board = self._read_board()
        alg   = self.algorithm.get()

        start = time.perf_counter()
        if alg == "AC-3":
            solved = solve_ac3(copy.deepcopy(board))
        else:
            solved = solve_backtrack(copy.deepcopy(board))
        elapsed = time.perf_counter() - start

        if solved is None:
            messagebox.showerror("Error", "No solution found!")
            return

        self.solution = solved
        for r in range(9):
            for c in range(9):
                if self.original[r][c] == 0:
                    entry = self.cells[(r, c)]
                    entry.config(state="normal", fg="#0066CC")
                    entry.delete(0, tk.END)
                    entry.insert(0, str(solved[r][c]))
                    entry.config(state="disabled")

        self.time_label.config(text=f"Time: {elapsed:.4f}s")

    # ── Hint ─────────────────────────────────

    def _hint(self):
        """Reveal one empty cell using the solution."""
        if not self.solution:
            board = self._read_board()
            self.solution = solve_backtrack(copy.deepcopy(board))
            if not self.solution:
                messagebox.showerror("Error", "Cannot compute hint.")
                return

        for r in range(9):
            for c in range(9):
                entry = self.cells[(r, c)]
                if self.original[r][c] == 0 and entry.get() == "":
                    entry.config(state="normal", fg="#008800")
                    entry.delete(0, tk.END)
                    entry.insert(0, str(self.solution[r][c]))
                    return

        messagebox.showinfo("Hint", "All cells are filled!")

    # ── Utility ──────────────────────────────

    def _read_board(self):
        """Read current grid values into a 9x9 list."""
        board = []
        for r in range(9):
            row = []
            for c in range(9):
                val = self.cells[(r, c)].get()
                row.append(int(val) if val.isdigit() else 0)
            board.append(row)
        return board


# ──────────────────────────────────────────────
# ENTRY POINT
# ──────────────────────────────────────────────

if __name__ == "__main__":
    app = SudokuApp()
    app.mainloop()

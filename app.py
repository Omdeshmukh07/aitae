import tkinter as tk
from tkinter import messagebox

CELL_SIZE = 30

class MazeSolver:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Maze Solver")

        self.rows = 6
        self.cols = 6
        self.grid = []
        self.buttons = []

        self.start = (0, 0)
        self.goal = (self.rows - 1, self.cols - 1)

        self.algo = tk.StringVar(value="bfs")

        self.create_controls()
        self.create_grid()

    def create_controls(self):
        frame = tk.Frame(self.root)
        frame.pack()

        tk.Label(frame, text="Rows").grid(row=0, column=0)
        self.row_input = tk.Entry(frame, width=5)
        self.row_input.insert(0, "6")
        self.row_input.grid(row=0, column=1)

        tk.Label(frame, text="Cols").grid(row=0, column=2)
        self.col_input = tk.Entry(frame, width=5)
        self.col_input.insert(0, "6")
        self.col_input.grid(row=0, column=3)

        tk.Label(frame, text="Algorithm").grid(row=0, column=4)
        tk.OptionMenu(frame, self.algo, "bfs", "dfs", "greedy", "astar").grid(row=0, column=5)

        tk.Button(frame, text="Create Grid", command=self.create_grid).grid(row=0, column=6)
        tk.Button(frame, text="Solve", command=self.solve_maze).grid(row=0, column=7)

    def create_grid(self):
        self.rows = int(self.row_input.get())
        self.cols = int(self.col_input.get())

        self.goal = (self.rows - 1, self.cols - 1)

        if hasattr(self, "grid_frame"):
            self.grid_frame.destroy()

        self.grid_frame = tk.Frame(self.root)
        self.grid_frame.pack()

        self.grid = [[0]*self.cols for _ in range(self.rows)]
        self.buttons = []

        for r in range(self.rows):
            row_btns = []
            for c in range(self.cols):
                btn = tk.Button(self.grid_frame, width=2, height=1,
                                command=lambda r=r, c=c: self.toggle_wall(r, c))
                btn.grid(row=r, column=c)

                if (r, c) == self.start:
                    btn.config(bg="green")
                elif (r, c) == self.goal:
                    btn.config(bg="red")

                row_btns.append(btn)
            self.buttons.append(row_btns)

    def toggle_wall(self, r, c):
        if (r, c) == self.start or (r, c) == self.goal:
            return

        if self.grid[r][c] == 0:
            self.grid[r][c] = 1
            self.buttons[r][c].config(bg="black")
        else:
            self.grid[r][c] = 0
            self.buttons[r][c].config(bg="SystemButtonFace")

    def neighbors(self, r, c):
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        result = []

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc] == 0:
                result.append((nr, nc))
        return result

    def solve_maze(self):
        algo = self.algo.get()

        frontier = [self.start]
        visited = set()
        parent = {}

        while frontier:
            if algo == "dfs":
                current = frontier.pop()
            else:
                current = frontier.pop(0)

            if current == self.goal:
                self.draw_path(parent)
                return

            visited.add(current)

            for n in self.neighbors(*current):
                if n not in visited:
                    parent[n] = current

                    if algo in ["greedy", "astar"]:
                        frontier.insert(0, n)
                    else:
                        frontier.append(n)

        messagebox.showinfo("Result", "No Path Found")

    def draw_path(self, parent):
        cur = self.goal

        while cur in parent:
            r, c = cur
            if cur != self.start and cur != self.goal:
                self.buttons[r][c].config(bg="yellow")
            cur = parent[cur]


if __name__ == "__main__":
    root = tk.Tk()
    app = MazeSolver(root)
    root.mainloop()
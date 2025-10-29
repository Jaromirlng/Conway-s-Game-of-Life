import tkinter as tk
from tkinter import messagebox, filedialog
import csv
import random


ROWS, COLS = 20, 20

tick = 1000


root = tk.Tk()
root.geometry("800x960")
root.title("Conway's Game of Life – Werte-Tabelle")

entry = tk.Entry(root)


state = [[0 for _ in range(COLS)] for _ in range(ROWS)]
buttons = [[None for _ in range(COLS)] for _ in range(ROWS)]


def render_cell(r, c):
    val = state[r][c]
    if val == 1:
        buttons[r][c].config(text="1", bg="black", fg="white",
                             activebackground="black", activeforeground="white",
                             state="normal")
    elif val == 0:
        buttons[r][c].config(text="0", bg="white", fg="black",
                             activebackground="white", activeforeground="black",
                             state="normal")
    else:
        buttons[r][c].config(text="×", bg="grey75", fg="grey25",
                             activebackground="grey75", activeforeground="grey25",
                             state="disabled")


def on_click(r, c):
    if state[r][c] == -1:
        return
    state[r][c] = 1 - state[r][c]
    render_cell(r, c)


grid_frame = tk.Frame(root)
grid_frame.pack(fill="both", expand=True, pady=8)

for r in range(ROWS):
    grid_frame.grid_rowconfigure(r, weight=1, uniform="rows")
    for c in range(COLS):
        grid_frame.grid_columnconfigure(c, weight=1, uniform="cols")
        btn = tk.Button(
            grid_frame,
            text="0",
            width=5, height=2,
            command=lambda r=r, c=c: on_click(r, c),
            relief="raised"
        )
        btn.grid(row=r, column=c, sticky="nsew", padx=1, pady=1)
        buttons[r][c] = btn
        render_cell(r, c)


def table_as_string():
    lines = []
    for r in range(ROWS):
        lines.append(" ".join(str(x) for x in state[r]))
    return "\n".join(lines)


def show_table():
    messagebox.showinfo("Tabelle (state)", table_as_string())
    print(state[0][0])


def export_csv():
    path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV", "*.csv"), ("Alle Dateien", "*.*")]
    )
    if not path:
        return
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(state)
    messagebox.showinfo("Export", f"Gespeichert als:\n{path}")


def check_nachbarn(state, row, col):

    count_alive = 0
    count_dead = 0

    for nr in [-1, 0, 1]:
        for nc in [-1, 0, 1]:
            if nr == 0 and nc == 0:
                continue

            r = row + nr
            c = col + nc

            if 0 <= r < ROWS and 0 <= c < COLS:
                if state[r][c] == 1:
                    count_alive += 1
                elif state[r][c] == 0:
                    count_dead += 1
    return count_alive, count_dead


def update_matrix():
    current = state
    next_state = [row[:] for row in current]

    for r in range(ROWS):
        for c in range(COLS):

            if current[r][c] == -1:
                next_state[r][c] = -1
                continue

            alive, _ = check_nachbarn(current, r, c)

            if alive == 8:
                next_state[r][c] = -1
                continue

            if current[r][c] == 1:
                next_state[r][c] = 1 if 2 <= alive <= 3 and alive <= 7 else 0

            else:
                next_state[r][c] = 1 if alive == 3 else 0

    for r in range(ROWS):
        for c in range(COLS):
            state[r][c] = next_state[r][c]
            render_cell(r, c)


laufend = False


def loop_update():
    global laufend
    if laufend:
        update_matrix()
        root.after(tick, loop_update)


def start_stop():
    global laufend
    laufend = not laufend
    if laufend:
        loop_update()


def randomize():
    total = ROWS * COLS
    amount = random.randint(1, total)
    new_rows = ROWS - 1
    new_cols = COLS - 1

    while amount > 0:
        x = random.randint(0, new_rows)
        y = random.randint(0, new_cols)
        state[x][y] = 1
        render_cell(x, y)
        amount -= 1


def clear_matrix():
    for r in range(len(state)):
        for c in range(len(state[r])):
            state[r][c] = 0
            render_cell(r, c)
    print("cleared")


def tick_rate():
    global tick
    tick = entry.get()
    try:
        tick = int(tick)
        print("zahl ist:", tick)
    except ValueError:
        print("gebe eine gültige zahl ein")


controls = tk.Frame(root)
controls.pack(fill="x", pady=6)

tk.Button(controls, text="Tabelle anzeigen",
          command=show_table).pack(side="left", padx=5)
tk.Button(controls, text="Als CSV speichern",
          command=export_csv).pack(side="left", padx=5)

tk.Button(controls, text="start/stop",
          command=start_stop).pack(side="left", padx=5)
tk.Button(controls, text="randomize",
          command=randomize).pack(side="left", padx=5)
tk.Button(controls, text="clear",
          command=clear_matrix).pack(side="left", padx=5)
tk.Button(controls, text="set tick rate",
          command=tick_rate).pack(side="left", padx=5)
entry.pack(side="left", padx=5)


root.mainloop()

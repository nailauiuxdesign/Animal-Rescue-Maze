import random
import time

from game_config import (
    COLS,
    GOAL_COL,
    GOAL_ROW,
    MAZE,
    NUM_FOOD,
    NUM_TRAPS,
    ROWS,
    START_COL,
    START_ROW,
)


#  HELPERS
# ─────────────────────────────────────────

def get_open_cells():
    cells = []
    for row in range(ROWS):
        for col in range(COLS):
            if MAZE[row][col] == 0:
                if (row, col) not in [(START_ROW, START_COL), (GOAL_ROW, GOAL_COL)]:
                    cells.append((row, col))
    return cells

def random_food():
    return set(random.sample(get_open_cells(), NUM_FOOD))

def random_traps():
    return set(random.sample(get_open_cells(), NUM_TRAPS))

def is_wall(row, col):
    if row < 0 or col < 0 or row >= ROWS or col >= COLS:
        return True
    return MAZE[row][col] == 1

def get_dpad_direction(click, dpad_bounds):
    if click is None or not dpad_bounds:
        return None
    cx, cy = click
    for direction, (x1, y1, x2, y2) in dpad_bounds.items():
        if x1 <= cx <= x2 and y1 <= cy <= y2:
            return direction
    return None

def reset():
    return {
        'row': START_ROW, 'col': START_COL,
        'score': 0, 'steps': 0,
        'collected':   set(),
        'food_cells':  random_food(),
        'trap_cells':  random_traps(),
        'won':         False,
        'lost':        False,
        'lost_reason': '',
        'btn_bounds':  None,
        'dpad_bounds': {},
        'last_key':    '',
        'move_timer':  0,
        'start_time':  time.time(),
        'screen_tick': 0,
        'frozen_time': None,
    }


# ─────────────────────────────────────────

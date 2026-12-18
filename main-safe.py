from graphics import Canvas
import time
import random

# ── Canvas & maze dimensions ──
CELL     = 28
COLS     = 15
ROWS     = 15
CANVAS_W = COLS * CELL   # 420
CANVAS_H = ROWS * CELL + 90   # 510
ASSET_DIR = 'assets'


def asset_path(filename):
    return ASSET_DIR + '/' + filename

MAZE = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,1,0,0,0,1,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,0,1,0,1,0,1],
    [1,0,1,0,0,0,0,0,1,0,0,0,1,0,1],
    [1,0,1,0,1,1,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,1,0,0,0,0,0,1,0,0,0,1],
    [1,1,1,0,1,0,1,1,1,0,1,0,1,1,1],
    [1,0,0,0,0,0,1,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,1,1,1,1,0,1],
    [1,0,1,0,0,0,0,0,0,0,0,0,1,0,1],
    [1,0,1,0,1,1,1,1,1,0,1,0,1,0,1],
    [1,0,0,0,1,0,0,0,1,0,1,0,0,0,1],
    [1,1,1,0,1,0,1,0,0,0,1,0,1,1,1],
    [1,0,0,0,0,0,1,0,1,0,0,0,1,1,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

# ── Game settings ──
START_ROW,  START_COL  = 1, 1
GOAL_ROW,   GOAL_COL   = 13, 11
NUM_FOOD     = 15
NUM_TRAPS    = 5
TRAP_PENALTY = 20
GAME_TIME    = 60   # seconds

# ── Colors ──
WALL_OVERLAY = '#00120160'
PATH_COLOR   = '#FFF3DC'
GOAL_COLOR   = '#80b701ff'
FOOD_COLOR   = '#c70c0cff'
HUD_BG       = '#2C1A0E'
HUD_ACCENT   = '#FF8C42'
HUD_TEXT     = '#FFE0B2'
HUD_DIM      = '#A0785A'
HUD_CARD     = '#3E2010'
WIN_PANEL    = '#1B4332'
WIN_SCORE    = '#FFD166'
BTN_COLOR    = '#E8871A'
BTN_TEXT     = '#2C1A0E'
ARROW_IDLE   = '#5A3020'
ARROW_LIT    = '#FF8C42'
ARROW_TXT    = '#FFE0B2'
LOST_TITLE   = '#c70c0cff'
GUIDE_BG     = '#fad795e3'


# ─────────────────────────────────────────
#  SPLASH / POSTER SCREEN
# ─────────────────────────────────────────

def draw_poster(canvas, poster_tick):
    canvas.crear_imagen(0, 0, asset_path('Splash.png'))

    colors = [BTN_TEXT, BTN_COLOR, GOAL_COLOR, WIN_SCORE, GOAL_COLOR, BTN_COLOR]
    color  = colors[poster_tick % len(colors)]
    dots   = ['', '.', '..', '...']
    dot    = dots[poster_tick % len(dots)]

    bx = (CANVAS_W // 2) - 50
    by = CANVAS_H - 58
    canvas.create_text(bx, by, 'PLAY GAME' + dot, color=color, font_size=18)
    canvas.create_text(bx, by, 'PLAY GAME' + dot, color=color, font_size=18)

    return (bx, by, bx+120, by+30)


# ─────────────────────────────────────────
#  INSTRUCTION GUIDE POPUP
# ─────────────────────────────────────────

def draw_guide(canvas, poster_tick):
    # Draw animated splash behind the guide card
    canvas.crear_imagen(0, 0, asset_path('Splash.png'))
    colors = [BTN_TEXT, BTN_COLOR, GOAL_COLOR, WIN_SCORE, GOAL_COLOR, BTN_COLOR]
    color  = colors[poster_tick % len(colors)]
    dots   = ['', '.', '..', '...']
    dot    = dots[poster_tick % len(dots)]
    bx = (CANVAS_W // 2) - 50
    by = CANVAS_H - 58
    canvas.create_text(bx, by, 'PLAY GAME' + dot, color=color, font_size=18)
    canvas.create_text(bx, by, 'PLAY GAME' + dot, color=color, font_size=18)
    poster_bounds = (bx, by, bx+120, by+30)

    # Guide card background
    mg  = 70
    rx1 = mg
    ry1 = mg
    rx2 = CANVAS_W - mg
    ry2 = CANVAS_H - mg
    rw  = rx2 - rx1
    r   = 16
    canvas.create_rectangle(rx1, ry1+r, rx2, ry2-r, GUIDE_BG)
    canvas.create_oval(rx2-r*2, ry1-5, rx2+5, ry1+r*2, HUD_CARD)

    # Title
    tx = rx1 + 50
    ty = ry1 + 50
    canvas.create_text(tx, ty, 'MAZE GUIDE', color=HUD_CARD, font_size=16)
    canvas.create_rectangle(tx, ty+18, rx2-56, ty+20, HUD_CARD)

    # Close X button
    cx_btn = rx2 - 21
    cy_btn = ry1 + 7
    canvas.create_text(cx_btn+2, cy_btn+1, 'X', color=GUIDE_BG, font_size=14)
    close_bounds = (cx_btn-2, cy_btn-2, cx_btn+18, cy_btn+18)

    # Content
    lx = tx
    y  = ty + 30

    canvas.create_text(lx, y, 'GOAL: Guide the cub safely home.', color=HUD_CARD, font_size=11)
    y += 25

    canvas.create_text(lx, y, 'FOOD  +10 pts each', color=HUD_CARD, font_size=11)
    y += 14
    canvas.create_oval(lx, y, lx+14, y+14, FOOD_COLOR)
    canvas.create_oval(lx+3, y+2, lx+8, y+7, '#fcf3d0ff')
    canvas.create_text(lx+20, y+2, 'Collect all 15 for +30 bonus.', color=HUD_CARD, font_size=11)
    y += 25

    canvas.create_text(lx, y, 'SPIKES  -20 pts', color=HUD_CARD, font_size=11)
    y += 14
    canvas.create_rectangle(lx, y, lx+14, y+14, HUD_CARD)
    for i in range(2):
        sx = lx + 2 + i * 6
        canvas.create_line(sx,   y+12, sx+3, y+2,  '#FF6A00')
        canvas.create_line(sx+3, y+12, sx+3, y+2,  '#FF8C00')
        canvas.create_line(sx,   y+12, sx+3, y+12, '#FFAA33')
    canvas.create_text(lx+20, y+2, 'Find another way around.', color=HUD_CARD, font_size=11)
    y += 25

    canvas.create_text(lx, y, 'SCORING', color=HUD_CARD, font_size=11)
    y += 14
    canvas.create_text(lx, y, '+50 — reach safe home', color=HUD_CARD, font_size=11)
    y += 12
    canvas.create_text(lx, y, '+30 — collect all food', color=HUD_CARD, font_size=11)
    y += 12
    canvas.create_text(lx, y, '+10 — each food picked', color=HUD_CARD, font_size=11)
    y += 25

    canvas.create_text(lx, y, 'TIME LIMIT', color=HUD_CARD, font_size=11)
    y += 14
    canvas.create_text(lx, y, str(GAME_TIME) + 's to reach home.', color=HUD_CARD, font_size=11)
    y += 20

    canvas.create_rectangle(lx, y, rx2-52, y+1, HUD_DIM)
    y += 12
    canvas.create_text(lx, y, 'CONTROLS', color=HUD_CARD, font_size=11)
    y += 14
    kx = lx
    for k in ['W', 'A', 'S', 'D']:
        canvas.create_rectangle(kx,   y,    kx+16, y+16, HUD_CARD)
        canvas.create_rectangle(kx+1, y+1,  kx+15, y+15, HUD_TEXT)
        canvas.create_text(kx+4, y+2, k, color=HUD_CARD, font_size=10)
        kx += 20
    canvas.create_text(kx+2, y+3, 'keys or arrows on CP!', color=HUD_CARD, font_size=10)

    # Invisible start bounds at bottom (PLAY GAME behind guide acts as start)
    sbw = 120
    sbx = rx1 + rw // 2 - sbw // 2
    sby = ry2 - 44
    start_bounds = (sbx, sby, sbx+sbw, sby+30)

    return close_bounds, start_bounds, poster_bounds


# ─────────────────────────────────────────
#  LEVEL 2 COMING SOON SCREEN
# ─────────────────────────────────────────

def draw_level2_screen(canvas, score, elapsed_time, collected, food_cells, tick):
    canvas.crear_imagen(0, 0, asset_path('Score.png'))
    pw = CANVAS_W - 135
    ph = -50
    px = 120
    py = (ROWS * CELL - ph) // 2

    canvas.create_text(px+55, py+12, 'LEVEL 2', color=WIN_PANEL, font_size=17)
    canvas.create_text(px+55, py+12, 'LEVEL 2', color=WIN_PANEL, font_size=17)
    canvas.create_text(px+17, py+70, 'Coming Soon!', color=HUD_CARD, font_size=24)

    bx = px + pw//2 - 112
    by = py + ph + 190
    canvas.create_rectangle(bx, by, bx+128, by+38, BTN_COLOR)
    canvas.create_text(bx+30, by+13, 'Play Again', color=BTN_TEXT, font_size=14)
    draw_running_dots(canvas, bx, by, 128, 38, tick)

    return (bx, by, bx+130, by+38)


# ─────────────────────────────────────────
#  WIN SCREEN  (Level 1 complete)
# ─────────────────────────────────────────

def draw_win_screen(canvas, score, elapsed_time, collected, food_cells, tick):
    canvas.crear_imagen(0, 0, asset_path('Score.png'))
    pw = CANVAS_W - 135
    ph = -50
    px = 120
    py = (ROWS * CELL - ph) // 2

    canvas.create_text(px+55, py+12, 'LEVEL 1', color=WIN_PANEL, font_size=17)
    canvas.create_text(px+55, py+12, 'LEVEL 1', color=WIN_PANEL, font_size=17)

    canvas.create_text(px+16, py+48, 'SCORE',    color=HUD_CARD, font_size=11)
    canvas.create_text(px+16, py+64, str(score), color=BTN_COLOR, font_size=20)

    canvas.create_text(px+pw//2, py+48, 'TIME',            color=HUD_CARD, font_size=11)
    canvas.create_text(px+pw//2, py+64, str(elapsed_time), color=BTN_COLOR, font_size=20)
    canvas.create_text(px+pw//2+22, py+74, 's',            color=HUD_DIM,  font_size=9)

    food_got = len(collected)
    canvas.create_text(px+16, py+97,
                       'FOOD: ' + str(food_got) + ' / ' + str(len(food_cells)),
                       color=HUD_CARD, font_size=11)
    bonus = '+50 goal bonus'
    if food_got == len(food_cells):
        bonus += '   +30 all food!'
    canvas.create_text(px+16, py+110, bonus, color=WIN_PANEL, font_size=11)

    bx = px + pw//2 - 112
    by = py + ph + 190
    canvas.create_rectangle(bx, by, bx+128, by+38, BTN_COLOR)
    canvas.create_text(bx+30, by+12, 'Next Level', color=BTN_TEXT, font_size=14)
    draw_running_dots(canvas, bx, by, 128, 38, tick)

    return (bx, by, bx+130, by+38)


# ─────────────────────────────────────────
#  LOST / GAME OVER SCREEN
# ─────────────────────────────────────────

def draw_lost_screen(canvas, score, elapsed_time, collected, food_cells, tick, lost_reason):
    canvas.crear_imagen(0, 0, asset_path('Lost.png'))
    pw = CANVAS_W - 135
    ph = -50
    px = 120
    py = (ROWS * CELL - ph) // 2

    subtitle = 'Ouch! You hit a Spike!' if lost_reason == 'trap' else '    Ouch! Time is up!  '
    canvas.create_text(px+40, py+12,  'GAME OVER', color=WIN_PANEL,  font_size=17)
    canvas.create_text(px+40, py+12,  'GAME OVER', color=WIN_PANEL,  font_size=17)
    canvas.create_text(px+32,  py+117, subtitle,    color=LOST_TITLE, font_size=12)

    canvas.create_text(px+16, py+50, 'SCORE',    color=HUD_CARD,  font_size=11)
    canvas.create_text(px+16, py+64, str(score), color=LOST_TITLE, font_size=20)

    canvas.create_text(px+pw//2, py+50, 'TIME',            color=HUD_CARD,   font_size=11)
    canvas.create_text(px+pw//2, py+64, str(elapsed_time), color=LOST_TITLE, font_size=20)
    canvas.create_text(px+pw//2+22, py+74, 's',            color=HUD_DIM,    font_size=9)

    food_got = len(collected)
    canvas.create_text(px+16, py+92,
                       'FOOD: ' + str(food_got) + ' / ' + str(len(food_cells)),
                       color=HUD_CARD, font_size=11)

    bx = px + pw//2 - 112
    by = py + ph + 195
    canvas.create_rectangle(bx, by, bx+128, by+38, BTN_COLOR)
    canvas.create_text(bx+30, by+12, 'Play Again', color=HUD_CARD, font_size=14)
    draw_running_dots(canvas, bx, by, 128, 38, tick)

    return (bx, by, bx+130, by+38)


# ─────────────────────────────────────────
#  HUD  (bottom bar during gameplay)
# ─────────────────────────────────────────

def draw_hud(canvas, score, collected, steps, food_cells, last_key, start_time, frozen_time):
    hy = ROWS * CELL
    canvas.create_rectangle(0, hy, CANVAS_W, hy+90, HUD_BG)
    canvas.create_rectangle(0, hy, CANVAS_W, hy+2,  HUD_ACCENT)

    # Food card
    total  = len(food_cells)
    eaten  = len(collected)
    remain = total - eaten
    canvas.create_rectangle(4, hy+5, 118, hy+90, HUD_CARD)
    canvas.create_text(10, hy+9,  'FOOD', color=HUD_DIM,  font_size=9)
    canvas.create_text(10, hy+24, str(remain) + '/' + str(total), color=HUD_TEXT, font_size=20)
    for i in range(total):
        dx = 10 + i * 7
        dy = hy + 60
        c  = HUD_CARD if i >= (total - eaten) else FOOD_COLOR
        canvas.create_oval(dx, dy, dx+5, dy+5, c)

    # Timer card
    if frozen_time is not None:
        remaining = max(0, GAME_TIME - frozen_time)
    else:
        remaining = max(0, int(GAME_TIME - (time.time() - start_time)))
    mins        = remaining // 60
    secs        = remaining % 60
    timer_color = LOST_TITLE if remaining <= 10 else HUD_TEXT
    canvas.create_rectangle(122, hy+5, 200, hy+90, HUD_CARD)
    canvas.create_text(128, hy+9,  'TIME', color=HUD_DIM, font_size=9)
    canvas.create_text(128, hy+24, '{:02d}:{:02d}'.format(mins, secs), color=timer_color, font_size=20)

    # Score + Steps card
    canvas.create_rectangle(204, hy+5, 278, hy+90, HUD_CARD)
    canvas.create_text(210, hy+9,  'SCORE',    color=HUD_DIM,  font_size=9)
    canvas.create_text(210, hy+24, str(score), color=HUD_TEXT, font_size=15)
    canvas.create_text(210, hy+48, 'STEPS',    color=HUD_DIM,  font_size=9)
    canvas.create_text(210, hy+63, str(steps), color=HUD_TEXT, font_size=15)

    dpad_bounds = draw_dpad(canvas, hy, last_key)
    return dpad_bounds


# ─────────────────────────────────────────
#  D-PAD  (directional control buttons)
# ─────────────────────────────────────────

def draw_dpad(canvas, hud_y, last_key):
    bw  = 30
    bh  = 22
    gap = -1
    hy  = hud_y

    zone_x     = 228
    zone_w     = CANVAS_W - zone_x
    inst_y     = hy + 7
    text_x     = zone_x + (zone_w - (bw * 2 + gap * 2)) // 2
    text_center = text_x + 54
    px         = text_center - (bw * 3 + gap * 2) // 2
    py         = inst_y + 14

    canvas.create_text(text_x, inst_y, 'W A S D or Arrow Keys', color=HUD_ACCENT, font_size=10)

    def draw_triangle(cx, cy, direction, color):
        s = 6
        if direction == 'Up':
            for i in range(s):
                canvas.create_line(cx-i, cy+i, cx+i, cy+i, color)
        elif direction == 'Down':
            for i in range(s):
                canvas.create_line(cx-i, cy-i, cx+i, cy-i, color)
        elif direction == 'Left':
            for i in range(s):
                canvas.create_line(cx+i, cy-i, cx+i, cy+i, color)
        elif direction == 'Right':
            for i in range(s):
                canvas.create_line(cx-i, cy-i, cx-i, cy+i, color)

    def btn(x, y, direction, active):
        bg    = ARROW_LIT if active else ARROW_IDLE
        inner = '#CC6A1A'  if active else '#3A1A08'
        canvas.create_rectangle(x+2, y,   x+bw-2, y+bh,   bg)
        canvas.create_rectangle(x,   y+2, x+bw,   y+bh-2, bg)
        canvas.create_rectangle(x+3, y+1, x+bw-3, y+bh-1, inner)
        canvas.create_rectangle(x+1, y+3, x+bw-1, y+bh-3, inner)
        canvas.create_rectangle(x+4, y+3, x+bw-4, y+bh-3, bg)
        tri_color = ARROW_TXT if not active else '#2C1A0E'
        draw_triangle(x + bw//2, y + bh//2, direction, tri_color)

    up_x   = px + bw + gap
    up_y   = py
    row1_y = py + bh + gap
    row2_y = py + (bh+gap) * 2
    mx     = px + bw + gap

    btn(up_x, up_y,            'Up',    last_key in ('Up',    'w', 'W'))
    btn(px,   row1_y,          'Left',  last_key in ('Left',  'a', 'A'))
    btn(px+(bw+gap)*2, row1_y, 'Right', last_key in ('Right', 'd', 'D'))
    btn(px+bw+gap, row2_y,     'Down',  last_key in ('Down',  's', 'S'))

    # Center nub
    canvas.create_oval(mx+9, row1_y+5, mx+bw-10, row1_y+bh-6, HUD_DIM)

    return {
        'Up':    (up_x,            up_y,    up_x+bw,          up_y+bh),
        'Left':  (px,              row1_y,  px+bw,             row1_y+bh),
        'Right': (px+(bw+gap)*2,   row1_y,  px+(bw+gap)*2+bw,  row1_y+bh),
        'Down':  (px+bw+gap,       row2_y,  px+(bw+gap)*2,     row2_y+bh),
    }


# ─────────────────────────────────────────
#  MAZE DRAWING
# ─────────────────────────────────────────

def draw_maze(canvas, collected, food_cells, trap_cells):
    canvas.crear_imagen(0, 0, asset_path('bg.png'))
    canvas.create_rectangle(CELL, CELL, (COLS-1)*CELL, (ROWS-1)*CELL, WALL_OVERLAY)

    for row in range(ROWS):
        for col in range(COLS):
            if MAZE[row][col] == 0:
                x1 = col * CELL
                y1 = row * CELL
                canvas.create_rectangle(x1, y1, x1+CELL, y1+CELL, PATH_COLOR)

    # Goal indicator
    gx = GOAL_COL * CELL
    gy = GOAL_ROW * CELL
    canvas.create_text(gx-28, gy+9, 'SAFE', color=HUD_CARD, font_size=10)
    canvas.crear_imagen(gx+12, gy-55, asset_path('Goal.png'))

    # Spike traps
    for (tr, tc) in trap_cells:
        tx1 = tc * CELL
        ty1 = tr * CELL
        canvas.create_rectangle(tx1+2, ty1+2, tx1+CELL-2, ty1+CELL-2, HUD_CARD)
        for i in range(3):
            sx = tx1 + 5 + i * 8
            canvas.create_line(sx,   ty1+CELL-5, sx+4, ty1+5,      '#FF6A00')
            canvas.create_line(sx+4, ty1+CELL-5, sx+4, ty1+5,      '#FF8C00')
            canvas.create_line(sx,   ty1+CELL-5, sx+4, ty1+CELL-5, '#FFAA33')

    # Food items
    for (fr, fc) in food_cells:
        if (fr, fc) not in collected:
            cx = fc * CELL + CELL // 2
            cy = fr * CELL + CELL // 2
            r  = CELL // 2 - 5
            canvas.create_oval(cx-r, cy-r, cx+r, cy+r, FOOD_COLOR)
            canvas.create_oval(cx-3, cy-r+2, cx+1, cy, '#fcf3d0ff')


# ─────────────────────────────────────────
#  CUB (player character)
# ─────────────────────────────────────────

def draw_cub(canvas, row, col):
    canvas.crear_imagen(col * CELL, row * CELL + 3, asset_path('Cubs.png'))


# ─────────────────────────────────────────
#  RUNNING DOTS  (animated button border)
# ─────────────────────────────────────────

def draw_running_dots(canvas, bx, by, bw, bh, tick):
    rx1 = bx + 3
    ry1 = by + 3
    rx2 = bx + bw - 3
    ry2 = by + bh - 3
    gap = 2

    positions = []
    x = rx1
    while x <= rx2:
        positions.append((x, ry1))
        x += gap
    y = ry1 + gap
    while y <= ry2:
        positions.append((rx2, y))
        y += gap
    x = rx2 - gap
    while x >= rx1:
        positions.append((x, ry2))
        x -= gap
    y = ry2 - gap
    while y > ry1:
        positions.append((rx1, y))
        y -= gap

    total = len(positions)
    for i, (dx, dy) in enumerate(positions):
        c = BTN_COLOR if (tick + i) % total % 3 == 0 else HUD_TEXT
        canvas.create_oval(dx-0.5, dy-0.5, dx+0.5, dy+0.5, c)


# ─────────────────────────────────────────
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
#  MAIN GAME LOOP
# ─────────────────────────────────────────

def main():
    canvas    = Canvas(CANVAS_W, CANVAS_H)
    state     = reset()
    MOVE_DELAY = 3

    # Show splash immediately then preload all images
    canvas.crear_imagen(0, 0, asset_path('Splash.png'))
    time.sleep(0.05)
    for _ in range(5):
        for img in ['Splash.png', 'bg.png', 'Goal.png', 'Cubs.png', 'Score.png', 'Lost.png']:
            canvas.crear_imagen(-9999, -9999, asset_path(img))
        time.sleep(0.05)
    time.sleep(0.3)

    # Screen state flags
    showing_poster   = True
    poster_tick      = 0
    guide_shown_once = False
    showing_guide    = False
    showing_level2   = False

    while True:
        canvas.clear()

        # ── Splash / Poster screen ──
        if showing_poster:
            poster_btn = draw_poster(canvas, poster_tick)
            poster_tick += 1
            click = canvas.get_last_click()
            if click is not None:
                cx, cy = click
                bx1, by1, bx2, by2 = poster_btn
                if bx1 <= cx <= bx2 and by1 <= cy <= by2:
                    if not guide_shown_once:
                        showing_poster = False
                        showing_guide  = True
                    else:
                        showing_poster = False
                        state = reset()
            time.sleep(0.08)
            continue

        # ── First-time instruction guide ──
        if showing_guide:
            guide_close, guide_start, p_bounds = draw_guide(canvas, poster_tick)
            poster_tick += 1
            click = canvas.get_last_click()
            if click is not None:
                cx, cy = click
                gx1, gy1, gx2, gy2 = guide_close
                if gx1 <= cx <= gx2 and gy1 <= cy <= gy2:
                    # X pressed — back to poster, guide won't show again
                    showing_guide    = False
                    showing_poster   = True
                    guide_shown_once = True
                px1, py1, px2, py2 = p_bounds
                if px1 <= cx <= px2 and py1 <= cy <= py2:
                    # PLAY GAME clicked through guide — start game
                    showing_guide    = False
                    guide_shown_once = True
                    state = reset()
            time.sleep(0.08)
            continue

        # ── Level 2 coming soon ──
        if showing_level2:
            btn = draw_level2_screen(canvas, state['score'], state['frozen_time'],
                                     state['collected'], state['food_cells'],
                                     state['screen_tick'])
            state['screen_tick'] += 1
            state['btn_bounds']   = btn
            click = canvas.get_last_click()
            if click is not None:
                cx, cy = click
                bx1, by1, bx2, by2 = state['btn_bounds']
                if bx1 <= cx <= bx2 and by1 <= cy <= by2:
                    showing_level2 = False
                    showing_poster = True
            time.sleep(0.08)
            continue

        # ── Win screen ──
        if state['won']:
            draw_maze(canvas, state['collected'], state['food_cells'], state['trap_cells'])
            btn = draw_win_screen(canvas, state['score'], state['frozen_time'],
                                  state['collected'], state['food_cells'],
                                  state['screen_tick'])
            state['screen_tick'] += 1
            state['btn_bounds']   = btn
            click = canvas.get_last_click()
            if click is not None:
                cx, cy = click
                bx1, by1, bx2, by2 = state['btn_bounds']
                if bx1 <= cx <= bx2 and by1 <= cy <= by2:
                    showing_level2    = True
                    state['screen_tick'] = 0
            time.sleep(0.08)
            continue

        # ── Lost / Game Over screen ──
        if state['lost']:
            draw_maze(canvas, state['collected'], state['food_cells'], state['trap_cells'])
            btn = draw_lost_screen(canvas, state['score'], state['frozen_time'],
                                   state['collected'], state['food_cells'],
                                   state['screen_tick'], state['lost_reason'])
            state['screen_tick'] += 1
            state['btn_bounds']   = btn
            click = canvas.get_last_click()
            if click is not None:
                cx, cy = click
                bx1, by1, bx2, by2 = state['btn_bounds']
                if bx1 <= cx <= bx2 and by1 <= cy <= by2:
                    state = reset()
            time.sleep(0.08)
            continue

        # ── Check time expiry ──
        if time.time() - state['start_time'] >= GAME_TIME:
            state['frozen_time'] = GAME_TIME
            state['lost_reason'] = 'time'
            state['lost']        = True

        # ── Active gameplay ──
        draw_maze(canvas, state['collected'], state['food_cells'], state['trap_cells'])
        draw_cub(canvas, state['row'], state['col'])
        dpad_bounds = draw_hud(canvas, state['score'], state['collected'],
                               state['steps'], state['food_cells'],
                               state['last_key'], state['start_time'],
                               state['frozen_time'])
        state['dpad_bounds'] = dpad_bounds

        new_row, new_col = state['row'], state['col']
        moved = False

        # Keyboard input
        key = canvas.get_last_key_press()
        if key in ('Up','w','W','Down','s','S','Left','a','A','Right','d','D'):
            state['last_key']   = key
            state['move_timer'] += 1
            if state['move_timer'] == 1 or state['move_timer'] > MOVE_DELAY:
                if   key in ('Up',    'w', 'W'): new_row -= 1
                elif key in ('Down',  's', 'S'): new_row += 1
                elif key in ('Left',  'a', 'A'): new_col -= 1
                elif key in ('Right', 'd', 'D'): new_col += 1
                moved = True
                if state['move_timer'] > MOVE_DELAY:
                    state['move_timer'] = MOVE_DELAY
        else:
            state['move_timer'] = 0
            state['last_key']   = ''

        # D-pad click input
        click = canvas.get_last_click()
        if click is not None and not moved:
            direction = get_dpad_direction(click, state['dpad_bounds'])
            if direction is not None:
                if   direction == 'Up':    new_row -= 1
                elif direction == 'Down':  new_row += 1
                elif direction == 'Left':  new_col -= 1
                elif direction == 'Right': new_col += 1
                state['last_key'] = direction
                moved = True

        # Apply movement if not hitting a wall
        if not is_wall(new_row, new_col):
            if (new_row, new_col) != (state['row'], state['col']):
                state['steps'] += 1
            state['row'], state['col'] = new_row, new_col

        pos = (state['row'], state['col'])

        # Food collection
        if pos in state['food_cells'] and pos not in state['collected']:
            state['collected'].add(pos)
            state['score'] += 10

        # Spike trap — deduct points, game over if score reaches 0
        if pos in state['trap_cells']:
            state['trap_cells'].discard(pos)
            state['score'] = max(0, state['score'] - TRAP_PENALTY)
            if state['score'] <= 0:
                state['frozen_time'] = int(time.time() - state['start_time'])
                state['lost_reason'] = 'trap'
                state['lost']        = True

        # Goal reached
        if state['row'] == GOAL_ROW and state['col'] == GOAL_COL:
            state['score'] += 50
            if len(state['collected']) == len(state['food_cells']):
                state['score'] += 30
            state['frozen_time'] = int(time.time() - state['start_time'])
            state['won']         = True

        time.sleep(0.08)


if __name__ == '__main__':
    main()

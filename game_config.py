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

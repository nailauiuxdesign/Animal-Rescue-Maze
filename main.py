import time

from graphics import Canvas

from game_config import CANVAS_H, CANVAS_W, GAME_TIME, asset_path
from game_state import get_dpad_direction, is_wall, reset
from rendering import (
    draw_cub,
    draw_guide,
    draw_hud,
    draw_level2_screen,
    draw_lost_screen,
    draw_maze,
    draw_poster,
    draw_win_screen,
)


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
# Animal Rescue Maze

<p align="center">
  <a href="https://codeinplace.stanford.edu/cip6/share/VtgSWTUFxWJYhFjlDUwF">
    <img src="https://img.shields.io/badge/PLAY%20THE%20GAME-Launch%20Game-e8871a?style=for-the-badge" alt="Play the Game">
  </a>
</p>

## About the Game

Animal Rescue Maze is a timed maze puzzle game about guiding a lost cub through
a dangerous forest and back to its safe home. Find food along winding paths,
avoid spike traps, and reach the goal before the 60-second timer expires.

Each food item is worth 10 points, reaching home earns 50 points, and collecting
all 15 food items adds a 30-point bonus. Spike traps deduct 20 points; the run
ends if your score reaches zero or time runs out before you get home.

Only Level 1 is playable right now. After completing it, the game shows a Level 2
preview. Planned ideas for that level include a larger maze, more traps, cub
choices, and a shorter time limit.

## Title

<p align="center">
  <img src="screenshots/title.png" alt="Animal Rescue Maze title screen">
</p>

The opening screen introduces the game. Selecting **PLAY GAME** opens the
instruction guide before the first run.

## Features

- A 15 x 15 maze with randomly placed food and spike traps on each new game.
- A 60-second countdown, score and step counters, and an on-screen directional pad.
- A first-time instruction guide, win and game-over screens, and a replay option.
- A Level 2 preview screen; the next level is not playable yet.

## How to Play

1. Select **PLAY GAME** on the title screen.
2. Use **W**, **A**, **S**, **D**, or the **arrow keys** to move. You can also click
   the on-screen directional pad.
3. Collect food and make your way to the **SAFE** goal before the 60-second timer
   expires.

### Scoring

| Action | Points |
| --- | ---: |
| Collect food | +10 each |
| Reach the safe goal | +50 |
| Collect all food | +30 bonus |
| Hit a spike trap | -20 |

The game ends if time runs out or a spike trap reduces your score to zero.

## Run the Game

This project uses the `graphics` module and `Canvas` API provided by the Stanford
Code in Place environment. Run it in an environment where that module is
available:

```bash
python main.py
```

Keep the game's image assets in the same directory as `main.py`; the game loads
them using relative paths. The `screenshots/` folder contains README previews.

## Project Files

| File | Description |
| --- | --- |
| `main.py` | Game loop, maze, controls, scoring, and screens |
| `bg.png` | Maze background |
| `Cubs.png` | Player character |
| `Goal.png` | Safe-home goal |
| `screenshots/title.png` | Title screen preview |
| `screenshots/play.png` | Play screen preview |
| `screenshots/gameplay.png` | Gameplay screenshot |
| `screenshots/gameLevelclear.png` | Level 1 completion screen |
| `screenshots/gametimeout.png` | Time-out screen |
| `screenshots/gamehitspike.png` | Spike-hit game-over screen |
| `screenshots/gamelevel2.png` | Level 2 preview screen |
| `Splash.png` | Title screen |
| `Score.png` | Win screen background |
| `Lost.png` | Game-over screen background |

## Game Play Screenshots

### Play Screen

<p align="center">
  <img src="screenshots/play.png" alt="Animal Rescue Maze play screen with the game objective and Play Game button">
</p>

This screen introduces the rescue objective and provides the **PLAY GAME**
button to begin.

### Game Play

<p align="center">
  <img src="screenshots/gameplay.png" alt="Animal Rescue Maze gameplay showing the maze, food, traps, and HUD">
</p>

The active maze view shows the cub, food, spike traps, safe-home goal, and HUD.
The HUD tracks the remaining food, timer, score, and steps; the directional pad
is available alongside keyboard controls.

### Level 1 Complete

<p align="center">
  <img src="screenshots/gameLevelclear.png" alt="Animal Rescue Maze Level 1 completion screen">
</p>

The completion screen summarizes the score, time, and food collected. It also
shows the goal bonus and the extra bonus for collecting all the food.

### Time Out

<p align="center">
  <img src="screenshots/gametimeout.png" alt="Animal Rescue Maze time-out screen">
</p>

If the 60-second timer expires before the cub reaches home, this screen shows
the final run details and offers a replay.

### Spike Hit

<p align="center">
  <img src="screenshots/gamehitspike.png" alt="Animal Rescue Maze spike-hit game-over screen">
</p>

This screen displays the spike-hit message, score, food collected, and replay
button.

### Level 2 Preview

<p align="center">
  <img src="screenshots/gamelevel2.png" alt="Animal Rescue Maze Level 2 coming-soon screen">
</p>

After Level 1, this preview announces that Level 2 is coming soon. The ideas
described above are planned additions; they are not playable in the current
version.

## Development

The game is written in Python using the `Canvas` API from the Code in Place
`graphics` library; it does not use a separate game engine. A main loop handles
keyboard and on-screen controls, movement and collision checks, the timer and
score, and transitions between the title, guide, gameplay, win, loss, and Level
2 preview screens. Canvas shapes, lines, and text are combined with PNG assets
to draw the game.

# Python Practice Playground

This repository contains simple and fun Python scripts for experimentation.

## Files
- `Hello.py` – Minimal example that prints `Hello World`.
- `sujay.py` – Colorful terminal experience:
  1. Centered animated greeting
  2. Sparkline mood graph
  3. ASCII forest with a flapping bird animation
  4. Interactive number guessing mini‑game

## Requirements
- Python 3.8+
- A terminal that supports ANSI colors (Windows 10+ PowerShell / Windows Terminal / macOS Terminal / most Linux terminals)

## Run
```bash
python sujay.py
```
Follow the on‑screen prompts. Press Enter to start the animation. Choose `y` to play the guessing game.

## Guessing Game Rules
- Range: 1–50
- You have 7 attempts
- Hints show closeness (🔥 very close, 🙂 close, ❄️ far)
- Score improves with speed and fewer attempts

## Customization (edit `sujay.py`)
| What | Where |
|------|-------|
| Animation speed | `delay` parameter in `animate_forest_bird()` |
| Bird travel length | `frames` parameter |
| Guess range | Change `random.randint(1, 50)` |
| Attempts | Modify `attempts = 7` |

## Troubleshooting
- Colors not showing on Windows: run in Windows Terminal or PowerShell (not old cmd.exe).
- Slow terminal: reduce `frames` or increase `delay`.

## License
See `LICENSE` (MIT unless modified).

Enjoy experimenting! Feel free to extend with more mini‑games or animations.
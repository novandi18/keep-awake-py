# Keep Awake

A tiny Python tool that subtly “jiggles” the mouse so your display stays awake. Run it on a **schedule** or in **infinite (24/7)** mode. Press `ESC` to stop anytime.

---

## Features

* Gentle cursor movement around the screen center (uses PyAutoGUI `moveTo`/`moveRel` and `size`).
* **Scheduled mode**: set start–end time and active weekdays.
* **Infinite mode**: keep alive 24/7 until you press `ESC`.
* Simple CLI via `argparse`. Global `ESC` listener via `keyboard`.

---

## Requirements

* **OS**: Windows recommended (for reliable global keyboard hooks)
* **Python**: 3.x
* **Packages**:

  * `pyautogui` — mouse/keyboard automation
  * `keyboard` — global hotkey / key events

Install:

```bash
pip install pyautogui keyboard
```

> If `ESC` isn’t detected, run your terminal **as Administrator** (Windows global hooks may require elevated privileges).

---

## Usage

Place `keep_awake_sched.py` in your project folder, then run one of the modes below.

### Infinite Mode (24/7)

```bash
python keep_awake_sched.py --infinite --interval 30
```

* `--interval` = seconds between jiggles (default `30`, minimum `5`)

### Scheduled Mode

```bash
# Mon–Fri, 09:00–18:00
python keep_awake_sched.py --days mon-fri --start 09:00 --end 18:00 --interval 30

# Every day, 20:00–02:00 (crosses midnight)
python keep_awake_sched.py --days everyday --start 20:00 --end 02:00 --interval 45
```

---

## CLI Options

| Option       | Default    | Example              | Description                        |
| ------------ | ---------- | -------------------- | ---------------------------------- |
| `--infinite` | off        | `--infinite`         | Ignore schedule; run continuously. |
| `--days`     | `everyday` | `mon-fri`, `mon,tue` | Active days (3-letter codes).      |
| `--start`    | `09:00`    | `08:30`              | Start time (24h `HH:MM`).          |
| `--end`      | `18:00`    | `17:00`              | End time (24h `HH:MM`).            |
| `--interval` | `30`       | `15`                 | Seconds between jiggles (min `5`). |

Accepted day tokens: `mon,tue,wed,thu,fri,sat,sun`, ranges like `mon-fri`, or `everyday`.

---

## How It Works (quick overview)

* Reads your screen resolution with `pyautogui.size()`.
* Periodically moves the cursor near the center using `pyautogui.moveTo(...)` plus a tiny `moveRel(...)` “micro-jiggle”.
* Listens for `ESC` globally to exit cleanly.

---

## Troubleshooting

* **ESC not detected**: try running as Administrator on Windows.
* **Movement too small/large**: adjust the random offset range inside the `jiggle()` function.
* **Wants fully silent movement?** Increase `--interval` to reduce frequency, or decrease offsets in `jiggle()`.

---

## Safety & Policy Notes

This utility only moves the mouse. In managed environments, the most robust approach is still setting OS **Power & Sleep** policies. Use responsibly and comply with company policies.

---

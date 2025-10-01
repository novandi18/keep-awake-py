# keep_awake_sched.py
import time, random, argparse, sys, datetime as dt
import pyautogui as pg
import keyboard

pg.FAILSAFE = False  # jangan auto-throw kalau kursor ke pojok

def parse_hhmm(s: str) -> dt.time:
    h, m = s.split(":")
    return dt.time(int(h), int(m))

DAY_MAP = {"mon":0,"tue":1,"wed":2,"thu":3,"fri":4,"sat":5,"sun":6}

def parse_days(s: str):
    s = s.strip().lower()
    if s in ("everyday","all"): return set(range(7))
    if "-" in s and "," not in s:
        a,b = s.split("-"); ai,bi = DAY_MAP[a[:3]], DAY_MAP[b[:3]]
        return set(range(ai, bi+1)) if ai <= bi else set(list(range(ai,7))+list(range(0,bi+1)))
    out=set()
    for tok in s.split(","):
        tok=tok.strip()[:3]
        if tok in DAY_MAP: out.add(DAY_MAP[tok])
    if not out: raise ValueError("days parse error")
    return out

def within_window(now: dt.datetime, t_start: dt.time, t_end: dt.time) -> bool:
    """Support 22:00–02:00 (lintas tengah malam)."""
    today = now.date()
    s = dt.datetime.combine(today, t_start)
    e = dt.datetime.combine(today, t_end)
    if e <= s:  # nyebrang midnight
        e += dt.timedelta(days=1)
        if now < s: now += dt.timedelta(days=1)
    return s <= now <= e

def jiggle():
    sw, sh = pg.size()
    cx, cy = sw // 2, sh // 2
    ox, oy = random.randint(-50, 50), random.randint(-50, 50)
    pg.moveTo(cx + ox, cy + oy, duration=0.2)
    time.sleep(0.1)
    pg.moveRel(random.randint(-3, 3), random.randint(-3, 3), duration=0.1)

def main():
    ap = argparse.ArgumentParser(description="Keep screen awake (scheduled or infinite).")
    ap.add_argument("--start", default="09:00", help="HH:MM start (ignored if --infinite)")
    ap.add_argument("--end",   default="18:00", help="HH:MM end (ignored if --infinite)")
    ap.add_argument("--days",  default="everyday", help="mon-fri | mon,tue | everyday (ignored if --infinite)")
    ap.add_argument("--interval", type=int, default=30, help="seconds between jiggles (min 5)")
    ap.add_argument("--infinite", action="store_true", help="run forever until ESC")
    args = ap.parse_args()

    t_start = parse_hhmm(args.start)
    t_end   = parse_hhmm(args.end)
    days    = parse_days(args.days) if not args.infinite else set(range(7))
    interval = max(5, args.interval)

    mode = "INFINITE" if args.infinite else f"{args.days} {args.start}–{args.end}"
    print(f"Mode: {mode}, interval {interval}s. Press ESC to exit.")

    elapsed = 0
    tick = 0.2  # resolusi cek tombol ESC
    try:
        while True:
            if keyboard.is_pressed('esc'):
                print("Exiting…"); sys.exit(0)

            if args.infinite:
                active = True
            else:
                now = dt.datetime.now()
                active = (now.weekday() in days) and within_window(now, t_start, t_end)

            if active:
                if elapsed <= 0:
                    jiggle()
                    elapsed = interval
                else:
                    elapsed -= tick
            else:
                elapsed = 0

            time.sleep(tick)
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()

"""is an 8 in 10 range right about 8 times in 10? this makes 300 trials where i know the real finish week and counts.

python check_forecast.py
"""
import numpy as np
import pandas as pd

from forecast import finish, forecast

rng = np.random.default_rng(99)
start, inside, middle_misses = pd.Timestamp("2026-01-05"), 0, []
TRIALS = 300
for trial in range(TRIALS):
    speeds = rng.gamma(2.2, 0.2, size=14)
    opened = rng.integers(0, 18, size=14)
    weekly = rng.poisson(np.where(np.arange(600)[:, None] >= opened, speeds, 0))
    now = 42
    rows = [(f"h{h}", "x", start + pd.Timedelta(weeks=w), weekly[w, h]) for h in range(14) for w in range(opened[h], now)]
    seen = pd.DataFrame(rows, columns=["hospital", "country", "week", "patients"])
    real = int((weekly.sum(axis=1).cumsum() >= 300).argmax())
    if real < now:
        TRIALS -= 1
        continue
    best, middle, worst = [(d - start).days // 7 for d in finish(forecast(seen, 300, runs=1000, seed=trial), 300, start + pd.Timedelta(weeks=now - 1))]
    inside += best <= real <= worst
    middle_misses.append(abs(middle - real))
print(f"the real finish was inside the range in {inside} of {TRIALS} trials ({inside / TRIALS:.0%})")
print(f"the middle guess was out by {np.median(middle_misses):.0f} weeks, typically")

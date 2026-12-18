"""A small 'Fuel Gauge' + Smart Routing demo for free AI tiers.

Stdlib only. Models both fixed-point resets and sliding-window resets, then
ranks accounts by remaining fraction and time-to-reset.
"""
from dataclasses import dataclass, field
from datetime import datetime, timedelta


@dataclass
class Account:
    service: str
    alias: str
    limit: int
    reset_type: str  # "fixed" or "sliding"
    used: int = 0
    window_start: datetime | None = None
    window_len: timedelta = timedelta(hours=5)
    last_reset: datetime | None = None

    def remaining(self, now: datetime) -> int:
        if self.reset_type == "sliding" and self.window_start:
            if now - self.window_start >= self.window_len:
                self.used = 0
                self.window_start = None
        if self.reset_type == "fixed" and self.last_reset:
            if (now - self.last_reset) >= timedelta(days=1):
                self.used = 0
                self.last_reset = now
        return max(0, self.limit - self.used)

    def reset_at(self, now: datetime) -> datetime:
        if self.reset_type == "sliding" and self.window_start:
            return self.window_start + self.window_len
        if self.reset_type == "fixed" and self.last_reset:
            return self.last_reset + timedelta(days=1)
        return now

    def use(self, now: datetime, n: int = 1):
        if self.remaining(now) == 0:
            raise RuntimeError(f"{self.service}/{self.alias} is empty")
        if self.reset_type == "sliding" and self.window_start is None:
            self.window_start = now
        if self.reset_type == "fixed" and self.last_reset is None:
            self.last_reset = now
        self.used += n

    def gauge(self, now: datetime) -> float:
        return 100.0 * self.remaining(now) / self.limit


def smart_route(accounts, now):
    def score(a):
        frac = a.remaining(now) / a.limit
        wait = max(0.0, (a.reset_at(now) - now).total_seconds())
        return (frac, -wait)  # prefer most remaining, then soonest reset
    live = [a for a in accounts if a.remaining(now) > 0]
    return max(live, key=score) if live else None


if __name__ == "__main__":
    now = datetime(2026, 1, 26, 9, 0)
    accounts = [
        Account("Claude", "Personal", 15, "sliding", used=15,
                window_start=now - timedelta(hours=2)),
        Account("Gemini", "Account 2", 50, "fixed", used=10,
                last_reset=now - timedelta(hours=20)),
        Account("ChatGPT", "Personal", 40, "fixed", used=35,
                last_reset=now - timedelta(hours=1)),
    ]
    for a in accounts:
        print(f"{a.service:8s} {a.alias:10s} gauge={a.gauge(now):5.1f}% "
              f"reset={a.reset_at(now):%H:%M}")
    best = smart_route(accounts, now)
    print("Smart route ->", f"{best.service} / {best.alias}" if best else "none")

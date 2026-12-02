from dataclasses import dataclass

@dataclass
class Process:
    pid: int
    ppid: int
    name: str
    utime: int
    stime: int
    starttime: int
    rss: int #resident set size (in bytes)
    state: str | None = None
    cpu: float | None = None
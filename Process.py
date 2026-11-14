from dataclasses import dataclass

@dataclass
class Process:
    pid: int
    ppid: int
    name: str
    state: str | None = None
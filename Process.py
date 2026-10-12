from dataclasses import dataclass

@dataclass
class Process:
    pid: int
    ppid: int
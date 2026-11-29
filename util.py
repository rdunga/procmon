
from procmon.Process import Process

def apply_filter(processes: list[Process], name: str | None = None, state: str | None = None,
                 pid: int | None = None, ppid : int | None = None ) -> list[Process]:
    filtered_processes = processes.copy()

    if name or state or pid is not None or ppid is not None:
        # atlease 1 filter is passed
        filtered_processes = list()

        #Only attempt filter if there is atleast 1 filter
        for x in processes:
            if state and state != x.state:
                continue
            elif name and name.lower() not in x.name.lower():
                continue
            elif pid is not None and pid != x.pid:
                continue
            elif ppid is not None and ppid != x.ppid:
                continue
            
            filtered_processes.append(x)

    return filtered_processes


def apply_sorting(processes : list[Process], sort_by: str | None = None) -> list[Process]:

    sorted_processes = processes.copy()
    key = None

    if sort_by is not None:
        if sort_by == 'cpu':
            key = lambda item : (item.cpu is not None, item.cpu)
        elif sort_by == 'memory':
            key = lambda item: (item.rss is not None, item.rss)
        else:
            raise ValueError(f"{sort_by} is not a valid sort_by value")

    if key is not None:
        sorted_processes = sorted(processes, key=key, reverse=True)

    return sorted_processes
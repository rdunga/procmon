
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


def apply_sorting(processes : list[Process]) -> list[Process]:
    sorted_processes = sorted(processes, key=lambda item : (item.cpu is not None, item.cpu)
                              , reverse=True)
    return sorted_processes
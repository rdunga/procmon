from pathlib import Path
from procmon.Process import Process

def fetch_processes() -> list[Process]:
    """
    Get all processes in the /proc directory.
    """
    process_list = []
    process_dir = Path("/proc")
    for dir_path in process_dir.iterdir():
        if dir_path.is_dir() and dir_path.name.isdigit():
            current_proc = get_process(dir_path)
            if current_proc:
                process_list.append(current_proc)

    return process_list


def get_process(process_dir : Path) -> Process | None:

    status_file = process_dir / "status"
    pid = int(process_dir.name)
    ppid = None
    #Check the status file for ppid
    try:
        with open(status_file, 'r') as f:
            for line in f:
                clean_line = line.strip()
                # Pick the line starting with PPID
                if clean_line.startswith("PPid:"):
                    ppid_val = clean_line.split(":")[1]
                    ppid = int(ppid_val.strip())
                    break
    except FileNotFoundError:
        # If file not found, assuming the process does not exist anymore. For any other exceptions,
        # the process stops.
        return None

    #If PPID is not found for any reason, skip the process for now.
    if ppid is None:
        return None

    return Process(pid, ppid)


def print_processes(proc_list : list[Process]):

    print(f"PID      PPID")
    print(f"-------------")
    for proc in proc_list:
        print(f"{proc.pid}      {proc.ppid}")
        
        
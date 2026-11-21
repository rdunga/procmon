from pathlib import Path
from procmon.Process import Process
from typing import TypedDict

class ProcessStatusInfo(TypedDict):
    pid: int
    ppid: int
    state: str | None

class ProcessStatInfo(TypedDict):
    utime: int
    stime: int
    starttime: int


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

    #Get the info from status file.
    status_info = get_status_info(process_dir)
    if status_info is None:
        return None

    process_name = get_proc_cmd_info(process_dir)
    if process_name is None:
        return None

    cpu_stat_info = get_proc_stat(process_dir)
    if cpu_stat_info is None:
        return None

    return Process(pid = status_info["pid"], ppid = status_info["ppid"]
                   , state= status_info["state"], name=process_name,
                     utime=cpu_stat_info["utime"], stime=cpu_stat_info["stime"],
                     starttime=cpu_stat_info["starttime"])


def get_status_info(process_dir : Path) -> ProcessStatusInfo | None :
    fstatus = process_dir / "status"
    pid = int(process_dir.name)
    ppid = None
    state = None
    #Check the status file
    try:
        with open(fstatus, 'r') as f:
            for line in f:
                clean_line = line.strip()
                # Pick the line starting with PPID
                if clean_line.startswith("PPid:"):
                    ppid_val = clean_line.split(":", 1)[1].strip()
                    ppid = int(ppid_val)
                elif clean_line.startswith("State:"):
                    state = clean_line.split(":", 1)[1].strip()

    except FileNotFoundError:
        # If file not found, assuming the process does not exist anymore. For any other exceptions,
        # the process stops.
        return None

    #If PPID is not found for any reason, skip the process for now.
    if ppid is None:
        return None

    return ProcessStatusInfo(pid=pid, ppid=ppid, state=state)

#Get only the command short name. this won't get the passed in args
def get_proc_cmd_info(process_dir : Path) -> str | None:
    fcmd = process_dir / "comm"
    comm_name = None
    try:
        with open(fcmd, 'r') as f:
            comm_name = f.readline().strip()
    except FileNotFoundError:
        return comm_name       

    return comm_name

#Get CPU clock ticks spent in user and kernel mode
def get_proc_stat(process_dir : Path) -> ProcessStatInfo | None:
    fname = process_dir / "stat"
    try:
        with open(fname, 'r') as f:
            content = f.readline()
            # Parse the fields from the file content
            pid, _, comm = content.partition("(")
            cmd, _, rest = comm.partition(")")
            fields = rest.strip().split()

            utime = int(fields[11]) # actual 14
            stime = int(fields[12]) # actual 15
            start_time = int(fields[19]) #actual 22      
    except FileNotFoundError:
        return None

    return ProcessStatInfo(utime= utime, stime= stime, starttime=start_time)

def print_processes(proc_list : list[Process]):

    print(f"PID      PPID      State      Name")
    print(f"--------------------------------------")
    for proc in proc_list:
        print(f"{proc.pid}      {proc.ppid}      {proc.state}      {proc.name}")
        


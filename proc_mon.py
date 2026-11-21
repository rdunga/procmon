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

#Get proc stat
def get_process(process_dir : Path) -> Process | None:
    fname = process_dir / "stat"
    try:
        with open(fname, 'r') as f:
            content = f.readline()
            # Parse the fields from the file content
            if "(" not in content or ")" not in content:
                return None

            pid, _, comm = content.partition("(")    
            cmd, _, rest = comm.rpartition(")")
            
            fields = rest.strip().split()

            state = fields[0] # actual 3
            ppid = int(fields[1]) # actual 4
            utime = int(fields[11]) # actual 14
            stime = int(fields[12]) # actual 15
            start_time = int(fields[19]) #actual 22      
    except FileNotFoundError:
        return None

    return Process(pid = int(pid), ppid = ppid, name = cmd, utime = utime,
                    stime = stime, starttime = start_time, state = state)

def print_processes(proc_list : list[Process]):

    print(f"PID      PPID      State      Name")
    print(f"--------------------------------------")
    for proc in proc_list:
        print(f"{proc.pid}      {proc.ppid}      {proc.state}      {proc.name}")
        


from pathlib import Path
from pmon.Process import Process
from pmon import config
import time


constant_clk_tcks = 100
constant_elapsed_secs = 2
constant_page_size = 16384


def fetch_processes(proc_path: Path = Path("/proc")) -> list[Process]:
    """
    Get all processes in the /proc directory.
    """
    process_list = [] 
    process_dir = proc_path

    sample1 = run_sampling(process_dir)

    start = time.monotonic()
    time.sleep(constant_elapsed_secs)
    latest_sample = run_sampling(process_dir)
    end = time.monotonic()

    elapsed_time = end - start

    for key, lproc in latest_sample.items():
        #Get proc from the first sample
        proc = sample1.get(key, None)

        if proc is not None:
            #this process is in both runs, so calculate cpu
            cpu = calculate_cpu(proc, lproc, elapsed_time)
            lproc.cpu = cpu
  
        process_list.append(lproc)

    return process_list

def run_sampling(process_dir : Path) -> dict[tuple[int, int], Process]:
    process_sample = dict[tuple[int, int], Process]()
    for dir_path in process_dir.iterdir():
            if dir_path.is_dir() and dir_path.name.isdigit():
                current_proc = get_process(dir_path)
                if current_proc:
                    process_sample[current_proc.pid, current_proc.starttime] = current_proc
    return process_sample

def calculate_cpu( sample_1: Process,
                  sample_2: Process, elapsed_time: float ) -> float | None:
    
    sample_clk_ticks_diff = (sample_2.utime + sample_2.stime) - (sample_1.utime + sample_1.stime)
    if sample_clk_ticks_diff < 0 or elapsed_time <= 0:
        return None
    
    diff_secs = sample_clk_ticks_diff/constant_clk_tcks

    #CPU utilization
    cpu = ((diff_secs/elapsed_time) * 100)/config.settings.core_count

    return round(cpu,2)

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
            
            if pid.strip() != process_dir.name.strip() or len(fields) < 22:
                return None
            
            state = fields[0] # actual 3
            ppid = int(fields[1]) # actual 4
            utime = int(fields[11]) # actual 14
            stime = int(fields[12]) # actual 15
            start_time = int(fields[19]) #actual 22     
            rss_page_count = int(fields[21]) #actual 24 - return pages count

            #convert rsspagecount to bytes
            rss = rss_page_count * config.settings.page_size
    except FileNotFoundError:
        return None

    return Process(pid = int(pid), ppid = ppid, name = cmd, utime = utime,
                    stime = stime, starttime = start_time, state = state, rss=rss)

def print_processes(proc_list : list[Process]):

    col_width = calculate_col_width(proc_list)
    header_str = build_header(col_width)
    
    print(f"{header_str}")
    print(f"{"-" * len(header_str)}")
    separator = f"|"
    for proc in proc_list:
        row = f"{proc.pid:>{col_width["pid"]}}"
        row += separator
        row += f"{proc.ppid:>{col_width["ppid"]}}"
        row += separator
        row += f"{proc.state:<{col_width["state"]}}"
        row += separator
        row += f"{proc.name:<{col_width["name"]}}"
        row += separator
        row += f"{proc.cpu if proc.cpu is not None else "None":>{col_width["cpu"]}}"
        row += separator
        row += f"{round((proc.rss/(1024*1024)),2):>{col_width["rss"]}}"
        row += separator

        print(row)

def calculate_col_width(proc_list: list[Process]) -> dict[str,int]:
    attrs = ["pid", "ppid", "state", "name", "cpu", "rss"]
    
    #min_colwidth = 5, for rss-convert to mib and round to 2 decimals.
    col_width = {prop: max(max((
        len(str(round(getattr(p, prop)/(1024*1024), 2))) if prop == "rss" 
        else len(str(getattr(p,prop))) 
        for p in proc_list if getattr(p,prop) is not None)
        , default=0),9)
                    for prop in attrs}

    return col_width

def build_header(col_width: dict[str, int]) -> str:

    header_str = "";
    for header, width in col_width.items():
        if "rss" == header:
            header = "RAM (MiB)"
            header_str += header  
        else:
            header_str += header.upper()    
        header_str += " " * (width - len(header.upper()))
        header_str += "|"

    return header_str



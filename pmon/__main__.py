from pmon.monitor import fetch_processes, print_processes
from pmon import util, config
import argparse, sys

parser = argparse.ArgumentParser(prog="procmon", description="monitor processes")
parser.add_argument("--state", type=str, choices= ["R","S","D","T","Z","I","X","W","t"]
                    , help="Filter the monitor by state. Use only valid options")
parser.add_argument("--pid", type=int,help= "Filter by pid")
parser.add_argument("--ppid", type=int, help= "Filter by ppid")
parser.add_argument("--name", type=str, help="Filter by name")
parser.add_argument("--sort", type=str, choices=["cpu","memory"], 
                    help= "Sort by cpu or memory.")

args = parser.parse_args()

try:
    config.settings.init_config()
except RuntimeError as ex:
    sys.exit(f"Failed to initialize the required configuration settings - {ex}" )

proclist = fetch_processes()
proclist = util.apply_filter(proclist, args.name, args.state, args.pid, args.ppid)
proclist = util.apply_sorting(proclist, args.sort)
print_processes(proc_list=proclist)

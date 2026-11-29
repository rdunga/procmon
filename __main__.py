from procmon.proc_mon import fetch_processes, print_processes
from procmon import util
import traceback


proclist = fetch_processes()
proclist = util.apply_filter(proclist)
proclist = util.apply_sorting(proclist)
print_processes(proc_list=proclist)

from procmon.proc_mon import fetch_processes, print_processes
import traceback


proclist = fetch_processes()
print_processes(proc_list=proclist)

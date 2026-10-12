import pathlib

def list_processes():
    """
    List all processes in the /proc directory.
    """
    process_dir = pathlib.Path("/proc")
    print(f"ProcessID | ParentProcessID")
    print(f"--------- | -----------------")
    for dir_path in process_dir.iterdir():
        try:
            if dir_path.is_dir() and dir_path.name.isdigit():
                # Get the process ID and parent process ID from the /proc/[pid]/status file
                status_file = dir_path / "status"
                pid = int(dir_path.name)
                ppid = None
                try:
                    with open(status_file, 'r') as f:
                        for line in f:
                            clean_line = line.strip()
                            # Pick the line that starts with PPid
                            if clean_line.startswith("PPid:"):
                                ppid = int(clean_line.split(":")[1])
                                break

                    print(f"{pid}          | {ppid}")
                except FileNotFoundError as fnfe:
                    print(f"status file for {dir_path} not found. Process probably terminated.")
        except Exception as e:
            print(f"Exception occured at directory - {dir_path} Investigate - {e}")
        
from pathlib import Path
from pmon import monitor

def create_test_data():

    #create a directory
    p = Path("tests/test_data/proc")
    p.mkdir(parents=True,exist_ok=True)

    if p.exists() and p.is_dir():
        #test_file1-Valid record
        proc_100 = p / "100"
        proc_100.mkdir(exist_ok=True)
        (proc_100 / "stat").write_text("100 (python3) S 1 100 100 0 -1 " \
        "4194560 1245 0 2 0 142 38 0 0 20 0 1 0 15420 " \
        "28450816 3120 18446744073709551615 94218493022208 " \
        "94218495148112 140728934121472 0 0 0 0 16781312 " \
        "0 0 0 0 17 2 0 0 0 0 0 94218497249280 94218497312456 " \
        "94218518220800 140728934125120 140728934125165 " \
        "140728934125165 140728934129642 0",encoding="utf-8")

        #test_file2-Missing closing parenthesis
        proc_101 = (p / "101")
        proc_101.mkdir(exist_ok=True)
        (proc_101 / "stat").write_text("101 (python3 S 1 101 101 0 -1 " \
        "4194560 1245 0 2 0 142 38 0 0 20 0 1 0 15420 " \
        "28450816 3120 18446744073709551615 94218493022208 " \
        "94218495148112 140728934121472 0 0 0 0 16781312 " \
        "0 0 0 0 17 2 0 0 0 0 0 94218497249280 94218497312456 " \
        "94218518220800 140728934125120 140728934125165 140728934125165 " \
        "140728934129642 0",encoding="utf-8")

        #test_file3-Fewer than 22 fields
        proc_102 = (p / "102")
        proc_102.mkdir(exist_ok=True)
        (proc_102 / "stat").write_text("102 (python3) S 1 102 102 0 -1 " \
        "4194560 1245 0 2 0 142 38 0 0 20 0 1",encoding="utf-8")

        #test_file4-Valid-looking record
        proc_xyz = (p / "xyz")
        proc_xyz.mkdir(exist_ok=True)
        (proc_xyz / "stat").write_text("103 (worker_proc) R 100 100 100 0 -1 4194304 3890 0 0 0 " \
        "512 94 0 0 20 0 4 0 18950 67108864 8192 18446744073709551615 94218493022208 94218495148112 " \
        "140728934121472 0 0 0 0 0 0 0 0 0 17 1 0 0 0 0 0 94218497249280 94218497312456 94218518220800 " \
        "140728934125120 140728934125165 140728934125165 140728934129642 0",encoding="utf-8")

        #test_file4-Valid-looking record with  pid + proc directory mismatch
        proc_103 = (p / "xyz")
        proc_103.mkdir(exist_ok=True)
        (proc_103 / "stat").write_text("104 (worker_proc) R 100 100 100 0 -1 4194304 3890 0 0 0 " \
        "512 94 0 0 20 0 4 0 18950 67108864 8192 18446744073709551615 94218493022208 94218495148112 " \
        "140728934121472 0 0 0 0 0 0 0 0 0 17 1 0 0 0 0 0 94218497249280 94218497312456 94218518220800 " \
        "140728934125120 140728934125165 140728934125165 140728934129642 0",encoding="utf-8")

    return p

def run_tests(proc_path:Path):
    return monitor.fetch_processes(proc_path)
    
print("Loaded module:", __name__)
if __name__ == "__main__":
    test_data_path = create_test_data()
    proc_list = run_tests(test_data_path)

    #assert:
    print(f"{"Valid Process Count : PASSED" if len(proc_list) == 1 else "Valid Process Count : FAILED"}")
    print(f"{"Valid Process Found : PASSED" if proc_list[0].pid == 100 else "Valid Process Found : FAILED"}")
    
    monitor.print_processes(proc_list)


        

    
    
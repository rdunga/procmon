from pathlib import Path
from pmon import monitor, config
from pmon.Process import Process

def create_test_proc_dir(test_name:str, pid:str):
    #create a directory
    p = Path(f"tests/test_data/{test_name}/{pid}")
    p.mkdir(parents=True,exist_ok=True)

    return p

def create_test_case1():
    #Create a directory
    proc_dir = create_test_proc_dir("test1","100")
    if proc_dir.exists() and proc_dir.is_dir():
        #test_file1-Valid record
        (proc_dir / "stat").write_text("100 (python3) S 1 100 100 0 -1 " \
        "4194560 1245 0 2 0 142 38 0 0 20 0 1 0 15420 " \
        "28450816 3120 18446744073709551615 94218493022208 " \
        "94218495148112 140728934121472 0 0 0 0 16781312 " \
        "0 0 0 0 17 2 0 0 0 0 0 94218497249280 94218497312456 " \
        "94218518220800 140728934125120 140728934125165 " \
        "140728934125165 140728934129642 0",encoding="utf-8")

    return proc_dir

def create_test_case2():
    #Create a directory
    proc_dir = create_test_proc_dir("test2","101")

    if proc_dir.exists() and proc_dir.is_dir():
        #test_file2-Missing closing parenthesis
        (proc_dir / "stat").write_text("101 (python3 S 1 101 101 0 -1 " \
        "4194560 1245 0 2 0 142 38 0 0 20 0 1 0 15420 " \
        "28450816 3120 18446744073709551615 94218493022208 " \
        "94218495148112 140728934121472 0 0 0 0 16781312 " \
        "0 0 0 0 17 2 0 0 0 0 0 94218497249280 94218497312456 " \
        "94218518220800 140728934125120 140728934125165 140728934125165 " \
        "140728934129642 0",encoding="utf-8")

    return proc_dir

def create_test_case3():
    #Create a directory
    proc_dir = create_test_proc_dir("test3","102")

    if proc_dir.exists() and proc_dir.is_dir():
        #test_file3-Fewer than 22 fields
        (proc_dir / "stat").write_text("102 (python3) S 1 102 102 0 -1 " \
        "4194560 1245 0 2 0 142 38 0 0 20 0 1",encoding="utf-8")

    return proc_dir

def create_test_case4():
    #Create a directory
    proc_dir = create_test_proc_dir("test4","xyz")

    if proc_dir.exists() and proc_dir.is_dir():
        #test_file4-Valid-looking record
        (proc_dir / "stat").write_text("103 (worker_proc) R 100 100 100 0 -1 4194304 3890 0 0 0 " \
        "512 94 0 0 20 0 4 0 18950 67108864 8192 18446744073709551615 94218493022208 94218495148112 " \
        "140728934121472 0 0 0 0 0 0 0 0 0 17 1 0 0 0 0 0 94218497249280 94218497312456 94218518220800 " \
        "140728934125120 140728934125165 140728934125165 140728934129642 0",encoding="utf-8")

    return proc_dir

def create_test_case5():
    #Create a directory
    proc_dir = create_test_proc_dir("test5","103")

    if proc_dir.exists() and proc_dir.is_dir():
        #test_file4-Valid-looking record with  pid + proc directory mismatch
        (proc_dir / "stat").write_text("104 (worker_proc) R 100 100 100 0 -1 4194304 3890 0 0 0 " \
        "512 94 0 0 20 0 4 0 18950 67108864 8192 18446744073709551615 94218493022208 94218495148112 " \
        "140728934121472 0 0 0 0 0 0 0 0 0 17 1 0 0 0 0 0 94218497249280 94218497312456 94218518220800 " \
        "140728934125120 140728934125165 140728934125165 140728934129642 0",encoding="utf-8")

    return proc_dir

def create_test_case6():
    #Create a directory
    proc_dir = create_test_proc_dir("test6","104")

    if proc_dir.exists() and proc_dir.exists():
        #test_file5-Valid-looking record with invalid ppid format.
        (proc_dir / "stat").write_text("104 (worker_proc) R INVALID_PPID100 100 100 0 -1 4194304 3890 0 0 0 " \
        "512 94 0 0 20 0 4 0 18950 67108864 8192 18446744073709551615 94218493022208 94218495148112 " \
        "140728934121472 0 0 0 0 0 0 0 0 0 17 1 0 0 0 0 0 94218497249280 94218497312456 94218518220800 " \
        "140728934125120 140728934125165 140728934125165 140728934129642 0",encoding="utf-8")

    return proc_dir
     

def run_tests(proc_path:Path):
    return monitor.fetch_processes(proc_path)
    
print("Loaded module:", __name__)
if __name__ == "__main__":

    #init sys config
    config.settings.init_config()

    #valid test case
    test_case1 = create_test_case1()
    proc_list = run_tests(test_case1.parent)
    
    #assert:
    print(f"{"Test Case1 - Valid Process Count : PASSED" if len(proc_list) == 1 else "Test Case1 - Valid Process Count : FAILED"}")
    print(f"{"Test Case1 - Valid Process Found : PASSED" if len(proc_list) > 0 and proc_list[0].pid == 100 else "Test Case1 - Valid Process Found : FAILED"}")

    #malformed stat - parenthesis missing
    test_case2 = create_test_case2()
    proc_list = run_tests(test_case2.parent)
        
    #assert:
    print(f"{"Test Case2(Missing parenthesis) : PASSED" if len(proc_list) < 1 else "Test Case2(Missing parenthesis) : FAILED"}")

    #Less than 22 fields
    test_case3 = create_test_case3()
    proc_list = run_tests(test_case3.parent)

    #assert:
    print(f"{"Test Case3(< 22 fields) : PASSED" if len(proc_list) < 1 else "Test Case3(< 22 fields) : FAILED"}")

    #Invalid process dir but valid stat record
    test_case4 = create_test_case4()
    proc_list = run_tests(test_case4.parent)

    #assert:
    print(f"{"Test Case4(Invalid process dir) : PASSED" if len(proc_list) < 1 else "Test Case4(Invalid process dir) : FAILED"}")

    #pid mismatch. pid vs stat.pid
    test_case5 = create_test_case5()
    proc_list = run_tests(test_case5.parent)
    
    #assert:
    print(f"{"Test Case5(PID MistMatch) : PASSED" if len(proc_list) < 1 else "Test Case5(PID MistMatch) : FAILED"}")

    #valid stat record with invalid ppid format.
    test_case6 = create_test_case6()
    try:
        proc_list = run_tests(test_case6.parent)
        print(f"{"Test Case6(Invalid PPID Format) : FAILED"}")
    except ValueError:
        print(f"{"Test Case6(Invalid PPID Format) : PASSED"}")
    
    test_case7 = create_test_case1()
    process = monitor.get_process(test_case7)

    #assert
    if process is not None and process.pid == 100 and process.state == "S" and isinstance(process, Process):
        print(f"{"Test Case7(get_process) : PASSED"}")
    else:
        print(f"{"Test Case7(get_process) : FAILED"}")

    #malformed case
    test_case8 = create_test_case2()
    process = monitor.get_process(test_case8)
    
    #assert
    if process is  None:
        print(f"{"Test Case8(get_process) : PASSED"}")
    else:
        print(f"{"Test Case8(get_process) : FAILED"}")

    #< 22 fields
    test_case9 = create_test_case3()
    process = monitor.get_process(test_case9)
    
    #assert
    if process is  None:
        print(f"{"Test Case9(get_process) : PASSED"}")
    else:
        print(f"{"Test Case9(get_process) : FAILED"}")

    test_case10 = create_test_case5()
    process = monitor.get_process(test_case10)

    #assert:
    if process is  None:
        print(f"{"Test Case10(get_process) : PASSED"}")
    else:
        print(f"{"Test Case10(get_process) : FAILED"}")
    

    test_case11 = create_test_case6()
    try:
        process = monitor.get_process(test_case11)
        print(f"{"Test Case11(get_process) : FAILED"}")
    except ValueError:
        print(f"{"Test Case11(get_process) : PASSED"}")
    
    
    #monitor.print_processes(proc_list)


        

    
    
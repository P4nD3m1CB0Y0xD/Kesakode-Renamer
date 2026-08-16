import textwrap

def gen_script(result_list: list, disassembler_name: str):
    generators = {
        "ida": gen_idapython_script,
        "ghidra": gen_ghidra_script,
        "binja": gen_binja_script,
    }
    
    slit_line = "-=-" * 60

    if disassembler_name == "all":
        gens = generators.values()
    else:
        gen = generators.get(disassembler_name)
        gens = [gen] if gen is not None else generators.values()
    
    for g in gens:
        print(slit_line)
        g(result_list)
        print(slit_line)


def gen_binja_script(result_list: list):
    BINJA_SCRIPT = textwrap.dedent(f"""
functions_list = {result_list}
for value in functions_list:
    try:
        addr = int(value["addr"], 16) 
        f = bv.get_function_at(addr)
        if "sub_" in f.name:
            old_name = f.name
            new_name = f.name = value["func"]
            print("Old name: " + old_name + "\\n\\t- New name: " + new_name)
    except:
        pass
    """)

    print(f"\n[+] Binary Ninja script:\n{BINJA_SCRIPT}\n")


def gen_idapython_script(result_list: list):
    IDA_SCRIPT = textwrap.dedent(f"""
functions_list = {result_list}
for value in functions_list:
    try:
        addr = int(value["addr"], 16)
        f = ida_funcs.get_func(addr)
        if not f:
            continue
        old_name = ida_funcs.get_func_name(f.start_ea)
        if "sub_" in old_name:
            new_name = value["func"]
            ida_name.set_name(f.start_ea, new_name, ida_name.SN_NOWARN)
            print("Old name: " + old_name + "\\n\\t- New name: " + new_name)
    except:
        pass         
    """)

    print(f"\n[+] IDA Pro script:\n{IDA_SCRIPT}\n")


def gen_ghidra_script(result_list: list):
    GHIDRA_SCRIPT = f"""
from ghidra.program.model.symbol import SourceType
function_manager = currentProgram.getFunctionManager()
functions_list = {result_list}
for value in functions_list:
    try:
        addr_str = value["addr"]
        addr = toAddr(addr_str)
        f = function_manager.getFunctionAt(addr)     
        if f is not None:
            old_name = f.getName()
            if "FUN_" in old_name:
                new_name = value["func"]
                f.setName(new_name, SourceType.USER_DEFINED)
                
                print("Old name: " + old_name + "\\n\\t- New name: " + new_name)
    except:
        pass
    """

    print(f"\n[+] Ghidra script:\n{GHIDRA_SCRIPT}\n")

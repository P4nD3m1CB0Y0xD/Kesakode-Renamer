# Kesakode-Renamer

Kesakode Renamer is a Python 3 script that generates plataform-specific renaming scripts for three major reverse-engieering suites: IDA Pro, Ghidra, and Binary Ninja.

The script parses CSV files exported from MalCat's Kesakode Hash Lookup service, using the `Address (VA`, `Level`, `Confidence` fields to identify matched functions and generate a script compatible with the selected platform. After importing the generated script, the corresponding functions are automatically renamed in the analysis database, helping analysts prioritize potentially relevant code for futher investigation.

> [!CAUTION]
> Kesakode matches may produce misleading results or false positives. Treat generated function names as analsis leads, not confirmed finding, and always validate each match through manual reverse engineering.

# Help Menu

```
$ python3 kesakode_renamer.py --help


Kesakode Renamer parses a CSV file exported from MalCat and generates a Python script that renames
functions in reverse engineering suites.

options:
  -h, --help                                 show this help message and exit
  -f, --filename FILENAME                    Path to the Kesakode CSV file
  -l, --level {library,clean,malicious,all}  Select the level for the matched function (default
                                             option = malicious).
  -d, --disassembler {ida,ghidra,binja,all}  Select a disassembler to generate the script (default
                                             option = all).
```

## Output Example:

```bash

[*] Kesakode Renamer
[+] Successfully processed 62 items matching level 'malicious':
{'addr': '0x180001540', 'func': 'kesakode_180001540_warmcookie'}
{'addr': '0x1800015b0', 'func': 'kesakode_1800015b0_warmcookie'}
{'addr': '0x180001830', 'func': 'kesakode_180001830_warmcookie'}
{'addr': '0x1800019c0', 'func': 'kesakode_1800019c0_warmcookie'}
{'addr': '0x180001a80', 'func': 'kesakode_180001a80_warmcookie'}
{'addr': '0x180001b70', 'func': 'kesakode_180001b70_warmcookie'}
{'addr': '0x180001c50', 'func': 'kesakode_180001c50_warmcookie'}
{'addr': '0x180001d20', 'func': 'kesakode_180001d20_warmcookie'}
{'addr': '0x180001e00', 'func': 'kesakode_180001e00_warmcookie'}
{'addr': '0x180001f20', 'func': 'kesakode_180001f20_warmcookie'}
{'addr': '0x1800026a0', 'func': 'kesakode_1800026a0_warmcookie'}
{'addr': '0x180002740', 'func': 'kesakode_180002740_warmcookie'}
{'addr': '0x180002e00', 'func': 'kesakode_180002e00_warmcookie'}
{'addr': '0x180003070', 'func': 'kesakode_180003070_warmcookie'}
{'addr': '0x180003300', 'func': 'kesakode_180003300_warmcookie'}
{'addr': '0x180003470', 'func': 'kesakode_180003470_warmcookie'}
{'addr': '0x1800036d0', 'func': 'kesakode_1800036d0_warmcookie'}
{'addr': '0x1800038a0', 'func': 'kesakode_1800038a0_warmcookie'}
{'addr': '0x180003a70', 'func': 'kesakode_180003a70_warmcookie'}
{'addr': '0x180003f60', 'func': 'kesakode_180003f60_warmcookie'}
{'addr': '0x180004160', 'func': 'kesakode_180004160_warmcookie'}
{'addr': '0x180004270', 'func': 'kesakode_180004270_warmcookie'}
{'addr': '0x1800046b0', 'func': 'kesakode_1800046b0_warmcookie'}
{'addr': '0x180004890', 'func': 'kesakode_180004890_warmcookie'}
{'addr': '0x180004d80', 'func': 'kesakode_180004d80_warmcookie'}
{'addr': '0x180004dc0', 'func': 'kesakode_180004dc0_warmcookie'}
{'addr': '0x180005000', 'func': 'kesakode_180005000_warmcookie'}
{'addr': '0x1800050d0', 'func': 'kesakode_1800050d0_warmcookie'}
{'addr': '0x180005d10', 'func': 'kesakode_180005d10_warmcookie'}
{'addr': '0x180005d60', 'func': 'kesakode_180005d60_warmcookie'}
{'addr': '0x180006160', 'func': 'kesakode_180006160_warmcookie'}
{'addr': '0x180006210', 'func': 'kesakode_180006210_warmcookie'}
{'addr': '0x180006300', 'func': 'kesakode_180006300_warmcookie'}
{'addr': '0x180006640', 'func': 'kesakode_180006640_warmcookie'}
{'addr': '0x180006770', 'func': 'kesakode_180006770_warmcookie'}
{'addr': '0x1800067d0', 'func': 'kesakode_1800067d0_warmcookie'}
{'addr': '0x180006890', 'func': 'kesakode_180006890_warmcookie'}
{'addr': '0x1800069b0', 'func': 'kesakode_1800069b0_warmcookie'}
{'addr': '0x1800069f0', 'func': 'kesakode_1800069f0_warmcookie'}
{'addr': '0x180006e50', 'func': 'kesakode_180006e50_warmcookie'}
{'addr': '0x180006f60', 'func': 'kesakode_180006f60_warmcookie'}
{'addr': '0x1800070a0', 'func': 'kesakode_1800070a0_warmcookie'}
{'addr': '0x1800074e0', 'func': 'kesakode_1800074e0_warmcookie'}
{'addr': '0x180007b90', 'func': 'kesakode_180007b90_warmcookie'}
{'addr': '0x180007c50', 'func': 'kesakode_180007c50_warmcookie'}
{'addr': '0x180007d50', 'func': 'kesakode_180007d50_warmcookie'}
{'addr': '0x180007e50', 'func': 'kesakode_180007e50_warmcookie'}
{'addr': '0x180007ea0', 'func': 'kesakode_180007ea0_warmcookie'}
{'addr': '0x180007f60', 'func': 'kesakode_180007f60_warmcookie'}
{'addr': '0x1800085c0', 'func': 'kesakode_1800085c0_warmcookie'}
{'addr': '0x180008940', 'func': 'kesakode_180008940_warmcookie'}
{'addr': '0x180008aa0', 'func': 'kesakode_180008aa0_warmcookie'}
{'addr': '0x180008cf0', 'func': 'kesakode_180008cf0_warmcookie'}
{'addr': '0x180008f40', 'func': 'kesakode_180008f40_warmcookie'}
{'addr': '0x180009260', 'func': 'kesakode_180009260_warmcookie'}
{'addr': '0x180009410', 'func': 'kesakode_180009410_warmcookie'}
{'addr': '0x180009460', 'func': 'kesakode_180009460_warmcookie'}
{'addr': '0x180009e38', 'func': 'kesakode_180009e38_warmcookie'}
{'addr': '0x180021294', 'func': 'kesakode_180021294_warmcookie'}
{'addr': '0x1800224fa', 'func': 'kesakode_1800224fa_warmcookie_badspace'}
{'addr': '0x180025458', 'func': 'kesakode_180025458_warmcookie'}
{'addr': '0x180025f08', 'func': 'kesakode_180025f08_warmcookie'}
-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=-

[+] IDA Pro script:

functions_list = [{'addr': '0x180001540', 'func': 'kesakode_180001540_warmcookie'}, {'addr': '0x1800015b0', 'func': 'kesakode_1800015b0_warmcookie'}, {'addr': '0x180001830', 'func': 'kesakode_180001830_warmcookie'}, {'addr': '0x1800019c0', 'func': 'kesakode_1800019c0_warmcookie'}, {'addr': '0x180001a80', 'func': 'kesakode_180001a80_warmcookie'}, {'addr': '0x180001b70', 'func': 'kesakode_180001b70_warmcookie'}, {'addr': '0x180001c50', 'func': 'kesakode_180001c50_warmcookie'}, {'addr': '0x180001d20', 'func': 'kesakode_180001d20_warmcookie'}, {'addr': '0x180001e00', 'func': 'kesakode_180001e00_warmcookie'}, {'addr': '0x180001f20', 'func': 'kesakode_180001f20_warmcookie'}, {'addr': '0x1800026a0', 'func': 'kesakode_1800026a0_warmcookie'}, {'addr': '0x180002740', 'func': 'kesakode_180002740_warmcookie'}, {'addr': '0x180002e00', 'func': 'kesakode_180002e00_warmcookie'}, {'addr': '0x180003070', 'func': 'kesakode_180003070_warmcookie'}, {'addr': '0x180003300', 'func': 'kesakode_180003300_warmcookie'}, {'addr': '0x180003470', 'func': 'kesakode_180003470_warmcookie'}, {'addr': '0x1800036d0', 'func': 'kesakode_1800036d0_warmcookie'}, {'addr': '0x1800038a0', 'func': 'kesakode_1800038a0_warmcookie'}, {'addr': '0x180003a70', 'func': 'kesakode_180003a70_warmcookie'}, {'addr': '0x180003f60', 'func': 'kesakode_180003f60_warmcookie'}, {'addr': '0x180004160', 'func': 'kesakode_180004160_warmcookie'}, {'addr': '0x180004270', 'func': 'kesakode_180004270_warmcookie'}, {'addr': '0x1800046b0', 'func': 'kesakode_1800046b0_warmcookie'}, {'addr': '0x180004890', 'func': 'kesakode_180004890_warmcookie'}, {'addr': '0x180004d80', 'func': 'kesakode_180004d80_warmcookie'}, {'addr': '0x180004dc0', 'func': 'kesakode_180004dc0_warmcookie'}, {'addr': '0x180005000', 'func': 'kesakode_180005000_warmcookie'}, {'addr': '0x1800050d0', 'func': 'kesakode_1800050d0_warmcookie'}, {'addr': '0x180005d10', 'func': 'kesakode_180005d10_warmcookie'}, {'addr': '0x180005d60', 'func': 'kesakode_180005d60_warmcookie'}, {'addr': '0x180006160', 'func': 'kesakode_180006160_warmcookie'}, {'addr': '0x180006210', 'func': 'kesakode_180006210_warmcookie'}, {'addr': '0x180006300', 'func': 'kesakode_180006300_warmcookie'}, {'addr': '0x180006640', 'func': 'kesakode_180006640_warmcookie'}, {'addr': '0x180006770', 'func': 'kesakode_180006770_warmcookie'}, {'addr': '0x1800067d0', 'func': 'kesakode_1800067d0_warmcookie'}, {'addr': '0x180006890', 'func': 'kesakode_180006890_warmcookie'}, {'addr': '0x1800069b0', 'func': 'kesakode_1800069b0_warmcookie'}, {'addr': '0x1800069f0', 'func': 'kesakode_1800069f0_warmcookie'}, {'addr': '0x180006e50', 'func': 'kesakode_180006e50_warmcookie'}, {'addr': '0x180006f60', 'func': 'kesakode_180006f60_warmcookie'}, {'addr': '0x1800070a0', 'func': 'kesakode_1800070a0_warmcookie'}, {'addr': '0x1800074e0', 'func': 'kesakode_1800074e0_warmcookie'}, {'addr': '0x180007b90', 'func': 'kesakode_180007b90_warmcookie'}, {'addr': '0x180007c50', 'func': 'kesakode_180007c50_warmcookie'}, {'addr': '0x180007d50', 'func': 'kesakode_180007d50_warmcookie'}, {'addr': '0x180007e50', 'func': 'kesakode_180007e50_warmcookie'}, {'addr': '0x180007ea0', 'func': 'kesakode_180007ea0_warmcookie'}, {'addr': '0x180007f60', 'func': 'kesakode_180007f60_warmcookie'}, {'addr': '0x1800085c0', 'func': 'kesakode_1800085c0_warmcookie'}, {'addr': '0x180008940', 'func': 'kesakode_180008940_warmcookie'}, {'addr': '0x180008aa0', 'func': 'kesakode_180008aa0_warmcookie'}, {'addr': '0x180008cf0', 'func': 'kesakode_180008cf0_warmcookie'}, {'addr': '0x180008f40', 'func': 'kesakode_180008f40_warmcookie'}, {'addr': '0x180009260', 'func': 'kesakode_180009260_warmcookie'}, {'addr': '0x180009410', 'func': 'kesakode_180009410_warmcookie'}, {'addr': '0x180009460', 'func': 'kesakode_180009460_warmcookie'}, {'addr': '0x180009e38', 'func': 'kesakode_180009e38_warmcookie'}, {'addr': '0x180021294', 'func': 'kesakode_180021294_warmcookie'}, {'addr': '0x1800224fa', 'func': 'kesakode_1800224fa_warmcookie_badspace'}, {'addr': '0x180025458', 'func': 'kesakode_180025458_warmcookie'}, {'addr': '0x180025f08', 'func': 'kesakode_180025f08_warmcookie'}]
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
            print("Old name: " + old_name + "\n\t- New name: " + new_name)
    except:
        pass


-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=-
-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=-

[+] Ghidra script:

from ghidra.program.model.symbol import SourceType
function_manager = currentProgram.getFunctionManager()
functions_list = [{'addr': '0x180001540', 'func': 'kesakode_180001540_warmcookie'}, {'addr': '0x1800015b0', 'func': 'kesakode_1800015b0_warmcookie'}, {'addr': '0x180001830', 'func': 'kesakode_180001830_warmcookie'}, {'addr': '0x1800019c0', 'func': 'kesakode_1800019c0_warmcookie'}, {'addr': '0x180001a80', 'func': 'kesakode_180001a80_warmcookie'}, {'addr': '0x180001b70', 'func': 'kesakode_180001b70_warmcookie'}, {'addr': '0x180001c50', 'func': 'kesakode_180001c50_warmcookie'}, {'addr': '0x180001d20', 'func': 'kesakode_180001d20_warmcookie'}, {'addr': '0x180001e00', 'func': 'kesakode_180001e00_warmcookie'}, {'addr': '0x180001f20', 'func': 'kesakode_180001f20_warmcookie'}, {'addr': '0x1800026a0', 'func': 'kesakode_1800026a0_warmcookie'}, {'addr': '0x180002740', 'func': 'kesakode_180002740_warmcookie'}, {'addr': '0x180002e00', 'func': 'kesakode_180002e00_warmcookie'}, {'addr': '0x180003070', 'func': 'kesakode_180003070_warmcookie'}, {'addr': '0x180003300', 'func': 'kesakode_180003300_warmcookie'}, {'addr': '0x180003470', 'func': 'kesakode_180003470_warmcookie'}, {'addr': '0x1800036d0', 'func': 'kesakode_1800036d0_warmcookie'}, {'addr': '0x1800038a0', 'func': 'kesakode_1800038a0_warmcookie'}, {'addr': '0x180003a70', 'func': 'kesakode_180003a70_warmcookie'}, {'addr': '0x180003f60', 'func': 'kesakode_180003f60_warmcookie'}, {'addr': '0x180004160', 'func': 'kesakode_180004160_warmcookie'}, {'addr': '0x180004270', 'func': 'kesakode_180004270_warmcookie'}, {'addr': '0x1800046b0', 'func': 'kesakode_1800046b0_warmcookie'}, {'addr': '0x180004890', 'func': 'kesakode_180004890_warmcookie'}, {'addr': '0x180004d80', 'func': 'kesakode_180004d80_warmcookie'}, {'addr': '0x180004dc0', 'func': 'kesakode_180004dc0_warmcookie'}, {'addr': '0x180005000', 'func': 'kesakode_180005000_warmcookie'}, {'addr': '0x1800050d0', 'func': 'kesakode_1800050d0_warmcookie'}, {'addr': '0x180005d10', 'func': 'kesakode_180005d10_warmcookie'}, {'addr': '0x180005d60', 'func': 'kesakode_180005d60_warmcookie'}, {'addr': '0x180006160', 'func': 'kesakode_180006160_warmcookie'}, {'addr': '0x180006210', 'func': 'kesakode_180006210_warmcookie'}, {'addr': '0x180006300', 'func': 'kesakode_180006300_warmcookie'}, {'addr': '0x180006640', 'func': 'kesakode_180006640_warmcookie'}, {'addr': '0x180006770', 'func': 'kesakode_180006770_warmcookie'}, {'addr': '0x1800067d0', 'func': 'kesakode_1800067d0_warmcookie'}, {'addr': '0x180006890', 'func': 'kesakode_180006890_warmcookie'}, {'addr': '0x1800069b0', 'func': 'kesakode_1800069b0_warmcookie'}, {'addr': '0x1800069f0', 'func': 'kesakode_1800069f0_warmcookie'}, {'addr': '0x180006e50', 'func': 'kesakode_180006e50_warmcookie'}, {'addr': '0x180006f60', 'func': 'kesakode_180006f60_warmcookie'}, {'addr': '0x1800070a0', 'func': 'kesakode_1800070a0_warmcookie'}, {'addr': '0x1800074e0', 'func': 'kesakode_1800074e0_warmcookie'}, {'addr': '0x180007b90', 'func': 'kesakode_180007b90_warmcookie'}, {'addr': '0x180007c50', 'func': 'kesakode_180007c50_warmcookie'}, {'addr': '0x180007d50', 'func': 'kesakode_180007d50_warmcookie'}, {'addr': '0x180007e50', 'func': 'kesakode_180007e50_warmcookie'}, {'addr': '0x180007ea0', 'func': 'kesakode_180007ea0_warmcookie'}, {'addr': '0x180007f60', 'func': 'kesakode_180007f60_warmcookie'}, {'addr': '0x1800085c0', 'func': 'kesakode_1800085c0_warmcookie'}, {'addr': '0x180008940', 'func': 'kesakode_180008940_warmcookie'}, {'addr': '0x180008aa0', 'func': 'kesakode_180008aa0_warmcookie'}, {'addr': '0x180008cf0', 'func': 'kesakode_180008cf0_warmcookie'}, {'addr': '0x180008f40', 'func': 'kesakode_180008f40_warmcookie'}, {'addr': '0x180009260', 'func': 'kesakode_180009260_warmcookie'}, {'addr': '0x180009410', 'func': 'kesakode_180009410_warmcookie'}, {'addr': '0x180009460', 'func': 'kesakode_180009460_warmcookie'}, {'addr': '0x180009e38', 'func': 'kesakode_180009e38_warmcookie'}, {'addr': '0x180021294', 'func': 'kesakode_180021294_warmcookie'}, {'addr': '0x1800224fa', 'func': 'kesakode_1800224fa_warmcookie_badspace'}, {'addr': '0x180025458', 'func': 'kesakode_180025458_warmcookie'}, {'addr': '0x180025f08', 'func': 'kesakode_180025f08_warmcookie'}]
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

                print("Old name: " + old_name + "\n\t- New name: " + new_name)
    except:
        pass


-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=-
-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=-

[+] Binary Ninja script:

functions_list = [{'addr': '0x180001540', 'func': 'kesakode_180001540_warmcookie'}, {'addr': '0x1800015b0', 'func': 'kesakode_1800015b0_warmcookie'}, {'addr': '0x180001830', 'func': 'kesakode_180001830_warmcookie'}, {'addr': '0x1800019c0', 'func': 'kesakode_1800019c0_warmcookie'}, {'addr': '0x180001a80', 'func': 'kesakode_180001a80_warmcookie'}, {'addr': '0x180001b70', 'func': 'kesakode_180001b70_warmcookie'}, {'addr': '0x180001c50', 'func': 'kesakode_180001c50_warmcookie'}, {'addr': '0x180001d20', 'func': 'kesakode_180001d20_warmcookie'}, {'addr': '0x180001e00', 'func': 'kesakode_180001e00_warmcookie'}, {'addr': '0x180001f20', 'func': 'kesakode_180001f20_warmcookie'}, {'addr': '0x1800026a0', 'func': 'kesakode_1800026a0_warmcookie'}, {'addr': '0x180002740', 'func': 'kesakode_180002740_warmcookie'}, {'addr': '0x180002e00', 'func': 'kesakode_180002e00_warmcookie'}, {'addr': '0x180003070', 'func': 'kesakode_180003070_warmcookie'}, {'addr': '0x180003300', 'func': 'kesakode_180003300_warmcookie'}, {'addr': '0x180003470', 'func': 'kesakode_180003470_warmcookie'}, {'addr': '0x1800036d0', 'func': 'kesakode_1800036d0_warmcookie'}, {'addr': '0x1800038a0', 'func': 'kesakode_1800038a0_warmcookie'}, {'addr': '0x180003a70', 'func': 'kesakode_180003a70_warmcookie'}, {'addr': '0x180003f60', 'func': 'kesakode_180003f60_warmcookie'}, {'addr': '0x180004160', 'func': 'kesakode_180004160_warmcookie'}, {'addr': '0x180004270', 'func': 'kesakode_180004270_warmcookie'}, {'addr': '0x1800046b0', 'func': 'kesakode_1800046b0_warmcookie'}, {'addr': '0x180004890', 'func': 'kesakode_180004890_warmcookie'}, {'addr': '0x180004d80', 'func': 'kesakode_180004d80_warmcookie'}, {'addr': '0x180004dc0', 'func': 'kesakode_180004dc0_warmcookie'}, {'addr': '0x180005000', 'func': 'kesakode_180005000_warmcookie'}, {'addr': '0x1800050d0', 'func': 'kesakode_1800050d0_warmcookie'}, {'addr': '0x180005d10', 'func': 'kesakode_180005d10_warmcookie'}, {'addr': '0x180005d60', 'func': 'kesakode_180005d60_warmcookie'}, {'addr': '0x180006160', 'func': 'kesakode_180006160_warmcookie'}, {'addr': '0x180006210', 'func': 'kesakode_180006210_warmcookie'}, {'addr': '0x180006300', 'func': 'kesakode_180006300_warmcookie'}, {'addr': '0x180006640', 'func': 'kesakode_180006640_warmcookie'}, {'addr': '0x180006770', 'func': 'kesakode_180006770_warmcookie'}, {'addr': '0x1800067d0', 'func': 'kesakode_1800067d0_warmcookie'}, {'addr': '0x180006890', 'func': 'kesakode_180006890_warmcookie'}, {'addr': '0x1800069b0', 'func': 'kesakode_1800069b0_warmcookie'}, {'addr': '0x1800069f0', 'func': 'kesakode_1800069f0_warmcookie'}, {'addr': '0x180006e50', 'func': 'kesakode_180006e50_warmcookie'}, {'addr': '0x180006f60', 'func': 'kesakode_180006f60_warmcookie'}, {'addr': '0x1800070a0', 'func': 'kesakode_1800070a0_warmcookie'}, {'addr': '0x1800074e0', 'func': 'kesakode_1800074e0_warmcookie'}, {'addr': '0x180007b90', 'func': 'kesakode_180007b90_warmcookie'}, {'addr': '0x180007c50', 'func': 'kesakode_180007c50_warmcookie'}, {'addr': '0x180007d50', 'func': 'kesakode_180007d50_warmcookie'}, {'addr': '0x180007e50', 'func': 'kesakode_180007e50_warmcookie'}, {'addr': '0x180007ea0', 'func': 'kesakode_180007ea0_warmcookie'}, {'addr': '0x180007f60', 'func': 'kesakode_180007f60_warmcookie'}, {'addr': '0x1800085c0', 'func': 'kesakode_1800085c0_warmcookie'}, {'addr': '0x180008940', 'func': 'kesakode_180008940_warmcookie'}, {'addr': '0x180008aa0', 'func': 'kesakode_180008aa0_warmcookie'}, {'addr': '0x180008cf0', 'func': 'kesakode_180008cf0_warmcookie'}, {'addr': '0x180008f40', 'func': 'kesakode_180008f40_warmcookie'}, {'addr': '0x180009260', 'func': 'kesakode_180009260_warmcookie'}, {'addr': '0x180009410', 'func': 'kesakode_180009410_warmcookie'}, {'addr': '0x180009460', 'func': 'kesakode_180009460_warmcookie'}, {'addr': '0x180009e38', 'func': 'kesakode_180009e38_warmcookie'}, {'addr': '0x180021294', 'func': 'kesakode_180021294_warmcookie'}, {'addr': '0x1800224fa', 'func': 'kesakode_1800224fa_warmcookie_badspace'}, {'addr': '0x180025458', 'func': 'kesakode_180025458_warmcookie'}, {'addr': '0x180025f08', 'func': 'kesakode_180025f08_warmcookie'}]
for value in functions_list:
    try:
        addr = int(value["addr"], 16)
        f = bv.get_function_at(addr)
        if "sub_" in f.name:
            old_name = f.name
            new_name = f.name = value["func"]
            print("Old name: " + old_name + "\n\t- New name: " + new_name)
    except:
        pass


-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=-
[+] Finished...
[!] Copy the output script and run it on your database!

```

# References:

- https://doc.malcat.fr/analysis/kesakode.html

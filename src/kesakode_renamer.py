from utils.script_gen import *
from utils.parser import *
from utils.args import get_parsed_arguments

def main():

    args = get_parsed_arguments()
    
    print("[*] Kesakode Renamer")
    
    if args.filename and args.level:
        results = kesakode_parser(filename=args.filename, _level=args.level)

        print(f"[+] Successfully processed {len(results)} items matching level '{args.level}':")
        for item in results:
            print(item)
    
        if args.disassembler:
            gen_script(result_list=results, disassembler_name=args.disassembler)    
    
    print("[+] Finished...")
    print("[!] Copy the output script and run it on your database!\n")    

if __name__ == "__main__":
    main()

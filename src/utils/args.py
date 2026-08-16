from argparse import ArgumentParser, HelpFormatter

def get_parsed_arguments() -> ArgumentParser:
    
    arg_style = lambda prog: HelpFormatter(prog, max_help_position=50, width=100)
    
    args = ArgumentParser(
        description="Kesakode Renamer parses a CSV file exported from MalCat and "
                    "generates a Python script that renames functions in reverse engineering suites.",
        formatter_class=arg_style
    )
    args.add_argument(
        "-f",
        "--filename",
        dest="filename",
        type=str,
        required=True,
        help="Path to the Kesakode CSV file"
    )
    args.add_argument(
        "-l",
        "--level",
        dest="level",
        type=str,
        required=False,
        default="malicious",
        choices=["library", "clean", "malicious", "all"],
        help="Select the level for the matched function (default option = malicious)."
    )
    args.add_argument(
        "-d",
        "--disassembler",
        dest="disassembler",
        type=str,
        choices=["ida", "ghidra", "binja", "all"],
        default="all",
        required=False,
        help="Select a disassembler to generate the script (default option = all)."
    )
    
    return args.parse_args()

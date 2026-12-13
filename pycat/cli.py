'''' This is a CLI folder that will register all the commands so that we explore depending on the terminal commands passed '''



# user-friendly command-line interfaces
import argparse
from typing import Any


def register_parser() -> argparse.Namespace:

    parse = argparse.ArgumentParser(
        prog="Njabs Pycat",
        description="A command-line tool for discovering, reading, and exploring files.",
        epilog="Text shown at the bottom of help."
    )

    # Add some arguments

    group_parse = parse.add_mutually_exclusive_group()

    # ================ List of Args ============================
    parse.add_argument("paths", nargs="*", help="One or more files or directories to explore.")
    parse.add_argument("-e", "--extension", nargs="*" , help="Filter files by extension")

    # ===================== Accept Int Only ======================
    parse.add_argument("-pr", "--preview", type=int, help="Display the first N lines")


    # ===================== Text Output file
    parse.add_argument("-o", "--output", help="Save the export to a file")

    # ================== Store True ===================
    group_parse.add_argument("-t", "--tree", action="store_true", help="Discover files inside subdirectories")
    group_parse.add_argument("-r", "--recursive", action="store_true", help="Discover files inside subdirectories")
    parse.add_argument("-n", "--number", action="store_true", help="Display line numbers")
    parse.add_argument("-li", "--list", action="store_true", help="List all folders and files in current Directory")
    parse.add_argument("-p", "--project", action="store_true", help="Look the entire project")
    parse.add_argument("-i", "--info", action="store_true", help="Display file information")


    return parse.parse_args()


def decide_execution(args: argparse.Namespace) -> dict[str, bool | list | str]:
    executables:  dict[str, bool | list | str]= {}
    all_list_args = read_list_args(args)
    all_true_args = read_all_true_args(args)
    all_integer_args = read_all_integer_args(args)
    executables.update(all_list_args)
    executables.update(all_true_args)
    executables.update(all_integer_args)
    if not args.paths: executables["paths"] = "."
    if args.output is not None: executables["output"] = args.output
    return executables


def read_all_integer_args(args: argparse.Namespace) -> dict[str, bool | list | str]:
    return {key:value for key, value in vars(args).items() if isinstance(value, int)}


def read_list_args(args: argparse.Namespace) -> dict[str, bool | list | str]:
    return {key: value for key, value in vars(args).items() if isinstance(value, list)}


def read_all_true_args(args: argparse.Namespace) -> dict[str, bool | list | str]:
    executables = {}
    for key, value in vars(args).items():

        if value:
            if key == "tree" or key == "recursive": executables["tree"] = value 
            else: executables[key] = value
    return executables

def main() -> dict[str, bool | list | str]:
    args : argparse.Namespace = register_parser()
    return decide_execution(args)


if __name__ == "__main__":
    print(main())
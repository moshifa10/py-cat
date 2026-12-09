'''' This is a CLI folder that will register all the commands so that we explore depending on the terminal commands passed '''



# user-friendly command-line interfaces
import argparse


def register_parser() -> argparse.ArgumentParser:

    parse = argparse.ArgumentParser(
        prog="Njabs Pycat",
        description="A command-line tool for discovering, reading, and exploring files.",
        epilog="Text shown at the bottom of help."  
    )

    # Add some arguments

    parse.add_argument("-h", "--help", help="Show this help message and exit.")
    parse.add_argument("-li", "--list", help="List all folders and files in current Directory")
    parse.add_argument("-r", "--recursive", help="Discover files inside subdirectories")
    parse.add_argument("-n", "--number", help="Display line numbers")
    parse.add_argument("-p", "--project", help="Look the entire project")


    parse.add_argument("-p", "--preview", help="Display the first N lines")
    parse.add_argument("-i", "--info", help="Display file information")
    parse.add_argument("-e", "--extension", help="Filter files by extension")
    parse.add_argument("-o", "--output", help="Save the export to a file")

    args = parse.parse_args()
    return args



if __name__ == "__main__":
    register_parser()
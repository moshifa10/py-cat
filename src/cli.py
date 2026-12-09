'''' This is a CLI folder that will register all the commands so that we explore depending on the terminal commands passed '''



# user-friendly command-line interfaces
import argparse


def register_parser() -> argparse.ArgumentParser:

    parse = argparse.ArgumentParser(
        prog="Njabs Pycat",
        description="pycat is a Python command-line utility for discovering, reading, inspecting, and exporting files. It can generate structured project exports containing file paths, directory structures, and file contents for sharing with AI tools.",
        epilog="Text shown at the bottom of help."
    )
    args = parse.parse_args()
    return args



if __name__ == "__main__":
    register_parser()
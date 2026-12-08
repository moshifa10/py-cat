from pathlib import Path

'''

Level 1 — Easy: Getting comfortable
Focus: Path, path properties, joining paths and inspecting filesystem locations.
Activities 1–5
Activity 1: Path Inspector
Create a Python script that accepts a path and displays information about it.

For a given path, display:
- Original path.
- Absolute path.
- Filename.
- File extension.
- Filename without extension.
- Parent directory.
- Whether the path exists.
- Whether it's a file or directory.
Tools: Path(), .resolve(), .name, .suffix, .stem, .parent, .exists(), .is_file(), .is_dir().


'''


def act1(path: str):

    p = Path(path)

    z = p.resolve()
    print(z)
    print(z.exists())
    print(p)

    print(Path("my_projects/py-cat").exists())

    print(f"Original Path -> {p}")

    print(p.absolute())

    print(p.name)
    print(p.suffix)
    print(p.stem)

    print(p.parent)

    
    if not p.exists():
        print("Path does not exists")
        return


    if p.is_file():
        print("It is a file")
    else:
        print("it is not a file")

    if p.is_dir():
        print("its  a dir")

    else:
        print("It's not a dir")





act1("py-tree/njabs.txt")
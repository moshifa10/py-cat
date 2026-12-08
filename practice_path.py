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


'''


def act1(path: str):

    p = Path(path)

    p = p.resolve()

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




''''

Activity 2: Path Builder
Create a directory structure using path objects.

Your target structure:
my_workspace/
├── documents/
│   ├── reports/
│   └── invoices/
├── images/
├── videos/
└── projects/
    ├── python/
    └── java/


Requirements:
- Construct the paths using Path.
- Display the paths you constructed.
- Make sure you understand how path joining works.
- Don't manually concatenate path strings.
'''


def create_dirs(*paths: str):

    for args in paths:
        path = Path(args)

        path.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)




        





if __name__ == "__main__":
    # act1("hello.txt")
    create_dirs("my_workspace", "my_workspace/documents/reports", "my_workspace/documents/invoices", "my_workspace/images", "my_workspace/videos", "my_workspace/projects", "my_workspace/projects/python", "my_workspace/projects/java" )
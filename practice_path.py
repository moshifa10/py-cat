from pathlib import Path
import os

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


def act2_create_dirs(*paths: str):

    for args in paths:
        path = Path(args)

        path.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)



'''

Activity 3: Directory Existence Checker
Create a script that checks whether a collection of paths exists.

For each path, report:
- Exists or doesn't exist.
- Is a directory or isn't.
- Is a file or isn't.
Test with both existing and nonexistent paths.

'''

def act_3_Existence(*paths: str):

 
    for idx, args in enumerate(paths, start=1):

        p = Path(args)
        print(f"Path {idx}: {p}")
        p = p.resolve()

        existing = f"This path exists : {p} " if p.exists() else f"This path doesn't exist {p}"
        print(existing)

        if p.is_dir():
            print("This path is a dir")

        # I can just say else cause if its not dir its a file then
        if p.is_file():
            print("This path is a file")

        print("\n\n")



'''
Activity 4: File Extension Explorer
Create a script that receives a directory and identifies all files inside it.

For every file, display:
report.pdf       -> .pdf
photo.jpg        -> .jpg
notes.txt        -> .txt
main.py          -> .py


Also calculate how many files have each extension.



'''



def act_4_ext_explorer(path: str):

    all_files = [file for file in Path(path).iterdir() if file.is_file()]

    for file in all_files:
        print(f"{file}\t -> {file.suffix}")
    

'''
Activity 5: Parent Directory Explorer
Create a script that displays the hierarchy of a given path.

For example:
D:\\projects\\pycat\\tests\\test_main.py


Expected information:
test_main.py
tests
pycat
projects
D:\\


Display the hierarchy from the file up to the filesystem root.

'''


def act_5_parent_explorer(path: str) -> None:

    p = Path(path).resolve()
    print(p.name if p.is_file() else p.absolute())
    roots = list(p.parents)
    for pth in roots:
        name = pth.name
        print(name if name else pth)

'''

Level 2 — Intermediate: Working with directories
Focus: directory traversal, filtering, searching and filesystem manipulation.
Activities 6–10
Activity 6: File Finder
Build a small file-search utility.

Requirements:
- Accept a directory.
- Accept a filename or extension.
- Search for matching files.
- Display all matches.
- Display the number of matches.
Example:
Search directory: ./my_workspace
Search extension: .py

Found:
main.py
utils.py
tests/test_main.py

Total: 3 files
'''

def act_6_file_finder(path: str, ext: str) -> None:
    p = Path(path).resolve()

    allfiles_ext = []
    all_folders: list[Path] = [p]

    while len(all_folders) > 0:
        current_folder = all_folders[0]

        py_files = sorted(current_folder.glob(f"*{ext}"))
        allfiles_ext.extend(py_files)

        for f in current_folder.iterdir():
            if f.is_dir() and f.name != ".git":
                all_folders.append(f)

        all_folders.pop(0)

    for file in allfiles_ext:
        print(file.name)


'''

Activity 7: Directory Size Explorer
Create a script that calculates the total size of files inside a directory.

Requirements:
- Display each file's size.
- Display the total size.
- Convert bytes into KB and MB.
- Allow the user to choose whether to include subdirectories.
Example:
main.py       2.4 KB
notes.txt     1.2 KB
image.png     450 KB

Total size:   453.6 KB
'''


def act_7_size_explorer(path: str) -> None:


    all_files: list[Path] = list(file for file in Path(path).rglob("*") if ".git" not in file.parts and file.is_file())

    for file in all_files:
        print(f"{file.name}  {file.stat().st_size} KB")



'''
Activity 8: File Organizer
Build a utility that organizes files according to their extensions.

Given:
Downloads/
├── report.pdf
├── image.jpg
├── photo.png
├── notes.txt
├── project.py
└── data.csv


Organize into:
Downloads/
├── PDFs/
│   └── report.pdf
├── Images/
│   ├── image.jpg
│   └── photo.png
├── Text/
│   └── notes.txt
├── Python/
│   └── project.py
└── CSV/
    └── data.csv


Requirements:
- Create destination directories when necessary.
- Move files to their appropriate locations.
- Don't accidentally overwrite existing files.
- Handle unknown extensions.
'''

def act_8_file_organizer(path: str, destination_folder: str) -> None:

    p = Path(path).resolve()
    print(p)

    extensions: dict[str, str] = {
        # Code & Web
        "py": "Python",
        "js": "JavaScript",
        "ts": "TypeScript",
        "html": "HTML",
        "css": "CSS",
        "sql": "SQL",

        # Data & Config
        "csv": "CSV",
        "json": "JSON",
        "yaml": "YAML",
        "yml": "YAML",
        "xml": "XML",
        "log": "Log File",

        # Text & Documents
        "txt": "Plain Text",
        "md": "Markdown",
        "pdf": "PDF",
        "docx": "Word Document",
        "xlsx": "Excel Spreadsheet",
        "pptx": "PowerPoint",

        # Media & Archives
        "png": "Images",
        "jpg": "Images",
        "jpeg": "Images",
        "mp3": "Audios",
        "mp4": "Videos",
        "zip": "ZIPs",
    }


    if not p.exists():
        print("Path doesn't Exists Please enter correct Path")
        return


    path: Path  = Path(destination_folder).resolve()
    if p.is_file():
        folder_name = Path(extensions.get(p.suffix.replace(".", ""), "Unknown"))
        target_path : Path = path / folder_name
        target_path.mkdir(parents=True, exist_ok=True)
        p.move_into(target_path)
        
    else:
        all_files: list[Path] = list(file for file in Path(p).rglob("*") if ".git" not in file.parts and file.is_file())

        

        for file in all_files:
            folder_name = Path(extensions.get(file.suffix.replace(".", ""), "Unknown"))
            target_path : Path = path / folder_name
            target_path.mkdir(parents=True, exist_ok=True)
            file.move_into(target_path)




'''

Activity 9: Duplicate Filename Detector
Create a script that searches a directory recursively for files sharing the same filename.

For example:
project/
├── main.py
├── backup/
│   └── main.py
└── old/
    └── main.py


Expected result:
Duplicate filenames:

main.py
  project/main.py
  project/backup/main.py
  project/old/main.py


Important: These files have the same name, but they aren't necessarily identical files.
'''

def act_9_dublicates_files(path: str):

    p = Path(path).resolve()

    all_files = [file for file in p.rglob("*") if ".git" not in file.parts and file.is_file()]

    dublicates: dict[str, list[str]] = {}

    
    for file in all_files:
        if file.name in dublicates:
            dublicates[file.name].append(file)
        else:
            dublicates[file.name] = [file]
    for name in dublicates:

        if len(dublicates[name]) > 1:
            print(f"\n\n {name}")

            for file in dublicates[name]:
                print(f"\t{file}")



    

'''

Activity 10: Directory Statistics
Build a directory analysis tool.

For a given directory, calculate:
- Total number of files.
- Total number of directories.
- Number of Python files.
- Number of image files.
- Number of PDF files.
- Largest file.
- Smallest file.
Display the results in a nicely formatted report.
'''

def act_10_directory_stats(path: str):


    p = Path(path).resolve()
    all_files = [file for file in p.rglob("*") if ".git" not in file.parts and file.is_file()]
    all_dir = [file for file in p.rglob("*") if ".git" not in  file.parts and file.is_dir()]

    stats : dict[str , int]= {}

    for file in all_files:
        if  file.suffix in stats:
            stats[file.suffix] += 1
        else:
            stats[file.suffix] = 1

    s : dict[Path, int] = { file : file.stat().st_size for file in all_files }


    print(f"Files Total: {len(all_files)}")
    print(f"Folder Total: {len(all_dir)}")

    for each in stats:
        print(f"Total number of {each} is : {stats[each]}")

    largest = 0
    name = ""

    for file in s:
        if s[file] > largest:
            largest = s[file]
            name = file

    print(f"Largest file {name} with {largest} KB")


    smallest = 111111111111111111111110
    name2 = ""

    for file in s:
        if s[file] < largest:
            smallest = s[file]
            name2 = file

    print(f"Smallest file {name2} with {smallest} KB")





'''

Activity 12: File Metadata Inspector
Build a utility that analyses file metadata.

For each file, display:
- Name.
- Extension.
- Size.
- Creation time, where supported.
- Last modification time.
- Last access time.
- Whether the file is readable or writable.


'''
    

def act_12_metedata(path: str ) -> None:


    p = Path(path).resolve()
    all_files: Path = [file for file in p.rglob("*") if ".git" not in file.parts and file.is_file()]


    print("####################")
    print("#### layout ########")
    print("####################")
    for idx, file in enumerate(all_files, start=1):
        file : Path

        print(f"\n\n{idx}")
        print(f"Name: {file.name}")
        print(f"Extension: {file.suffix}")
        print(f"Size: {file.stat().st_size}")
        print(f"Creation Time: {file.stat().st_birthtime}")
        print(f"Last modified: {file.stat().st_mtime}")
        print(f"Last access time: {file.stat().st_atime}")
        print(f"Readable: {os.access(file, os.R_OK)} \t\t\t\t writable {os.access(file, os.W_OK)}")


'''

Activity 13: Directory Synchronization Checker
Imagine you have two directories:
source/
├── main.py
├── config.json
└── data.csv

backup/
├── main.py
└── old.txt


Build a tool that compares their contents.

It should identify:
- Files present in source but missing in backup.
- Files present in backup but missing in source.
- Files that exist in both.
- Files with different sizes.
Do not actually copy or delete anything. This is an analysis tool.
'''

    


if __name__ == "__main__":

    # act1("hello.txt")
    # act2_create_dirs("my_workspace", "my_workspace/documents/reports", "my_workspace/documents/invoices", "my_workspace/images", "my_workspace/videos", "my_workspace/projects", "my_workspace/projects/python", "my_workspace/projects/java" )


    # act_3_Existence("D:/wtc/data-engineering-project-2024", "my_workspace/documents", "my_workspace/projects/java", "D:/my_projects/py-tree/njabs.txt")
    # act_4_ext_explorer(".")
    # act_5_parent_explorer("./practice_path.py")
    # act_6_file_finder(".", ".py")
    # act_7_size_explorer(".")
    # act_8_file_organizer("my_workspace/documents", "structured")
    # act_9_dublicates_files("act9_example/")
    # act_10_directory_stats(".")
    act_12_metedata(".")



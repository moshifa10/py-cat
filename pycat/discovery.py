from pathlib import Path

IGNORED_DIRS = {".venv", ".git", "__pycache__"}

class Discovery:

    def __init__(self, paths: list[str]):
        self.paths: list[str] = paths
        self.inspected_recurse = False
        

    def check_paths(self) -> dict[str, bool]:
        # dict Key, value -> path: Exists
        validation : dict[str, bool] =  {path: self.is_real_path(path) for path in self.paths}
        return validation
    
    def is_real_path(self, path: str) -> bool:
        return Path(path).exists()

    def classification(self) -> tuple[dict[str, str], dict[str, bool]]:
        validation_of_paths : dict[str, bool] = self.check_paths()
        # is file or dir
        classi : dict[str , str] = {path: "file" if Path(path).is_file() else "dir" for path in validation_of_paths if validation_of_paths[path]} 
        not_existing : dict[str, bool] =  {path: validation_of_paths[path] for path in validation_of_paths if not validation_of_paths[path]}
        return classi, not_existing

    def inspect_dir(self, path_dir: str) -> dict[str, str]:
        return {
            path: "file" if path.is_file() else "dir" 
            for path in Path(path_dir).resolve().iterdir() 
            if ".git" not in path.parts and ".venv" not in path.parts
        }

    def inspect(self) -> dict[Path, dict[Path, str]]:
        classified = self.classification()[0]
        return {Path(path).resolve(): self.inspect_dir(path) for path in classified if classified[path] == "dir" }


    def inspect_recurse(self, is_recurse: bool = False) -> dict[Path, list[Path]]:
        everything: dict[str, Path] = {}
        if is_recurse:
            inspected: dict[Path, dict[Path, str]] = self.inspect()
            for i in inspected:
                p = Path(i).resolve()
                all_files = [
                    path for path in p.rglob("*")
                    if  not IGNORED_DIRS.intersection(path.parts)
                    and path.suffix != ".pyc"
                ]
                everything[p] = all_files
        else:
            return None

        self.inspected_recurse = True
        return everything

    def filter_files(self , extensions: list[str], is_recurse: bool = False) -> list[Path]:
        all_files = []
        ps = self.check_paths()
        for path in ps:
            if ps[path]:
                p = Path(path).resolve() 
                if is_recurse:
                    for j in extensions:
                        all_files.extend(i for i in p.rglob(f"*{j}") if not IGNORED_DIRS.intersection (i.parts) and i.suffix != ".pyc")
                else:
                    for j in extensions:
                        all_files.extend(i for i in p.glob(f"*{j}") if not IGNORED_DIRS.intersection (i.parts) and i.suffix != ".pyc")
        return all_files

    def filter_by_names(self, names: list[str], is_recurse: bool = False) -> list[Path]:
        all_files = []
        ps = self.check_paths()
        for path in ps:
            if ps[path]:
                p = Path(path).resolve() 
                if is_recurse:
                    for j in names:
                        all_files.extend(i for i in p.rglob(f"*{j}") if not IGNORED_DIRS.intersection (i.parts) and i.suffix != ".pyc")
                else:
                    for j in names:
                        all_files.extend(i for i in p.glob(f"*{j}") if not IGNORED_DIRS.intersection (i.parts) and i.suffix != ".pyc")
        return all_files
        


    def exclude_files(self, extensions: list[str], is_recurse: bool = False) -> list[Path]:

        all_files: list[Path] = []
        ps = self.check_paths()
        for path in ps:
            if ps[path]:
                p = Path(path).resolve() 
                if is_recurse:
                    all_files.extend(i for i in p.rglob("*") if not IGNORED_DIRS.intersection (i.parts) and i.suffix != ".pyc" and i.is_file())
                else:
                    all_files.extend(i for i in p.glob(f"*") if not IGNORED_DIRS.intersection (i.parts) and i.suffix != ".pyc" and i.is_file())
        # fILTER
        filtered = [path for path in all_files  if not path.suffix in extensions]
        return filtered


    def exclude_by_names(self, names: list[str], is_recurse: bool = False) -> list[Path]:

        all_files: list[Path] = []
        ps = self.check_paths()
        for path in ps:
            if ps[path]:
                p = Path(path).resolve()
                if is_recurse:
                    all_files.extend(
                        i
                        for i in p.rglob("*")
                        if not IGNORED_DIRS.intersection(i.parts)
                        and i.suffix != ".pyc"
                        and i.is_file()
                    )
                else:
                    all_files.extend(
                        i
                        for i in p.glob("*")
                        if not IGNORED_DIRS.intersection(i.parts)
                        and i.suffix != ".pyc"
                        and i.is_file()
                    )
        # fILTER
        filtered = [
            path
            for path in all_files
            if path.stem not in names and not set(path.parts).intersection(names)
        ]
        return filtered


            






if __name__ == "__main__":

    # discovery = Discovery([".", "practice_path.py", "Njabs.txt", "D:/wtc/practicec-beam"])
    discovery = Discovery(["."])

    # print(discovery.check_paths())
    # print(discovery.classification())
    # print(discovery.inspect_dir("."))
    # print(discovery.inspect())
    # print(discovery.inspect_recurse(True))
    # print(discovery.filter_files([".py",".html"], True))
    # print(discovery.exclude_files(".py"))
    # print(discovery.exclude_by_names(["practice_path"]))
    print(discovery.filter_by_names(["practice_path.py"]))


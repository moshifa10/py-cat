from pathlib import Path

IGNORED_DIRS = {".venv", ".git", "__pycache__"}

class Discovery:

    def __init__(self, paths: list[str]):
        self.paths: list[str] = paths
        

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

    def inspect(self) -> dict[str, dict[str, str]]:
        classified = self.classification()[0]
        return {path: self.inspect_dir(path) for path in classified if classified[path] == "dir" }


    def inspect_recurse(self, is_recurse: bool) -> dict[str, Path]:
        everything: dict[str, Path] = {}
        if is_recurse:
            inspected = self.inspect()
            for i in inspected:
                p = Path(i).resolve()
                all_files = [
                    path for path in p.rglob("*")
                    if path.is_file()
                    and not IGNORED_DIRS.intersection(path.parts)
                    and path.suffix != ".pyc"
                ]
                everything[i] = all_files
        else:
            return "Can't call is recurse when there's no recursive configured"

        return everything



if __name__ == "__main__":
    discovery = Discovery([".", "practice_path.py", "Njabs.txt", "D:/wtc/practicec-beam"])

    # print(discovery.check_paths())
    # print(discovery.classification())
    # print(discovery.inspect_dir("."))
    # print(discovery.inspect())
    print(discovery.inspect_recurse(True))


from pathlib import Path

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
        

        






if __name__ == "__main__":
    discovery = Discovery([".", "practice_path.py", "Njabs.txt"])

    print(discovery.check_paths())
    print(discovery.classification())


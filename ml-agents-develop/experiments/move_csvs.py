import shutil
import sys
from pathlib import Path

LOG_DIR = Path("../Project/projectBuild.app/EpisodeLogs")

def archive_run(run_id):
    config_path = Path("configs") / (run_id + ".yaml")
    run_folder = Path("data") / run_id

    if not config_path.exists():
        raise RuntimeError("no yaml file for run")
    if run_folder.exists():
        raise RuntimeError("run folder already exists")

    pid_dirs = [p for p in LOG_DIR.iterdir() if p.is_dir()]
    if len(pid_dirs) == 0:
        raise RuntimeError("no log folders")

    run_folder.mkdir(parents=True)
    for path in pid_dirs:
        shutil.move(str(path), str(run_folder/path.name))
    shutil.copy(str(config_path), str(run_folder/ "configuration.yaml"))
    print(f"moved {len(pid_dirs)} files")


def main():
    if len(sys.argv) == 2:
        try:
            archive_run(sys.argv[1])
        except RuntimeError as error:
            raise SystemExit(str(error))

    else :
        print("nope")


if __name__ == "__main__":
    main()
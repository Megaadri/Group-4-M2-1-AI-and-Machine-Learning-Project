from pathlib import Path
from subprocess import run
from tkinter import Tk, filedialog as pick

# This is to hide the root Tkinter window
Tk().withdraw()

# Select files and directories
# Opens up a file dialog UI for mlagents-learn / Unity / YAML
trainer = pick.askopenfilename(title="Select mlagents-learn.exe")
game = pick.askopenfilename(title="Select Unity executable")
configs = Path(pick.askdirectory(title="Select YAML folder"))

# Get run range from user
start = int(input("First run: "))
end = int(input("Last run: "))

# Get training settings
device = input("Training device (cpu/cuda): ")
envs = input("Number of environments: ")

# Run the trainer for each configuration file in the specified range
for i in range(start, end + 1):
    config = configs / f"run_{i:03d}.yaml"
    run([trainer, config, "--env", game, "--run-id", config.stem,
         "--num-envs", envs, "--torch-device", device,
         "--results-dir", Path(__file__).parent / "results", "--no-graphics"])
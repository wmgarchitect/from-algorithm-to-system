"""python -m runs a package's __main__.py as the program."""
import subprocess
import sys

run = subprocess.run([sys.executable, "-m", "geometry"],
                     capture_output=True, text=True)
print(run.stdout, end="")

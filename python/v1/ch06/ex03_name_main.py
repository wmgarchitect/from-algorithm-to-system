"""__name__ is "__main__" only in the file Python was asked to run."""
import subprocess
import sys

import areas

print("imported, area is", areas.area_m2(3.6, 4.0))
run = subprocess.run([sys.executable, "areas.py"],
                     capture_output=True, text=True)
print(run.stdout, end="")

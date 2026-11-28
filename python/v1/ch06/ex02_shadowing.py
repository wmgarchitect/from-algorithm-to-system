"""The script's own folder comes first on the module search path."""
import subprocess
import sys

result = subprocess.run([sys.executable, "shadow/report.py"],
                        capture_output=True, text=True)
print(result.stdout, end="")

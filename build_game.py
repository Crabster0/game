import shutil
import subprocess
import sys
 
subprocess.run([sys.executable, "-m", "pygbag", "--build", "hra"], check=True)
shutil.rmtree("static/game", ignore_errors=True)
shutil.copytree("hra/build/web", "static/game")
print("Hotovo")
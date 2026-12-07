from pathlib import Path
import subprocess
import sys

folder = Path.cwd()
use_shred = False

for arg in sys.argv[1:]:
    if arg == '-s':
        use_shred = True
    elif arg == '--help':
        print('sd OR self destruct is used to delete a tree of files. \n\n-s         shred files before deleting\n--help     show this screen!')
        sys.exit()
    else:
        folder = Path(arg)

this_script = Path(__file__).resolve()

for root, dirs, filenames in folder.walk():
    for filename in filenames:
        file = root / filename
        if file.resolve() == this_script:   # make sure we dont delete sd file
            continue
        if use_shred:
            subprocess.run(['shred', '-z', '-u', str(file)])   # overwrite, then delete
        else:
            file.unlink()

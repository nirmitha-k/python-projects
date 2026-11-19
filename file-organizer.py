import shutil #moving files
from pathlib import Path

DRY_RUN = False
SOURCE = Path("F:\python-projects\organizer_test")

if not SOURCE.is_dir():
    print("folder not found:",SOURCE)
    raise SystemExit

moved=skipped=errors=0

for file in SOURCE.iterdir():
    if not file.is_file():
        continue

    if file.name.startswith("."):
        continue

    #skip file with no extension
    if not file.suffix:
        print("SKIP(no ext):",file.name)
        skipped+=1
        continue

    #folder name = without extension and in lowercase 
    folder = SOURCE/file.suffix.lstrip(".").lower()
    dest = folder / file.name

    if dest.exists():
        print("SKIP(exists):",file.name)
        skipped+=1
        continue

    if DRY_RUN:
        print("WOULD MOVE:",file.name,"->",folder.name+"/")
        moved+=1
    else:
        folder.mkdir(exist_ok=True)
        shutil.move(str(file),str(dest))
        print("MOVED:",file.name,"->",folder.name+"/")
        moved+=1
print(f"\nDone {moved} moved, {skipped} skipped")

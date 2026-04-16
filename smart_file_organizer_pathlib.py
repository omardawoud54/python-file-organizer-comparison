from pathlib import Path

print("Your current path", Path.cwd())

folder_path = Path(input("Put your folder path here : ").strip())
num_files = 0
num_folders = 0

extensions = {
  "Images": [".jpg", ".png", ".jpeg"],
  "Docs": [".pdf", ".docx", ".txt"],
  "Videos": [".mp4", ".mkv"]
}

def make_folder(name):
  name.mkdir(exist_ok=True)

for f in folder_path.glob("*"):
  print(f"{"File" if f.is_file() else "Folder"} : {f.name}")
  
  if f.is_dir():
    num_folders += 1
  else:
    num_files += 1
    file_extntion = f.suffix.lower()
    for category, ext_list in extensions.items():
      if file_extntion in ext_list:
        category_path = folder_path / category
        make_folder(category_path)
        new_file_path = category_path / f.name
        f.rename(new_file_path)
        break
    else:
      other_path = folder_path / "Other"
      make_folder(other_path)
      new_file_path = other_path / f.name
      f.rename(new_file_path)

print(f"files was : {num_files}\nfolders was : {num_folders}")
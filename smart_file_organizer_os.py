import os

print("Your current path", os.getcwd())

folder_path = input("Put your folder path here : ").strip()
num_files = 0
num_folders = 0

extensions = {
  "Images": [".jpg", ".png", ".jpeg"],
  "Docs": [".pdf", ".docx", ".txt"],
  "Videos": [".mp4", ".mkv"]
}

def make_folder(name):
  if not os.path.exists(name):
    os.mkdir(name)

for f in os.listdir(folder_path):
  f_path = os.path.join(folder_path, f)
  print(f"{"File" if os.path.isfile(f_path) else "Folder"} : {f}")
  
  if os.path.isdir(f_path):
    num_folders += 1
  else:
    num_files += 1
    file_extension = os.path.splitext(f)[1].lower()
    for category, ext_list in extensions.items():
      if file_extension in ext_list:
        category_path = os.path.join(folder_path, category)
        make_folder(category_path)
        new_file_path = os.path.join(category_path, f)
        os.rename(f_path, new_file_path)
        break
    else:
      other_path = os.path.join(folder_path, "Others")
      make_folder(other_path)
      new_file_path = os.path.join(other_path, f)
      os.rename(f_path, new_file_path)

print(f"files was : {num_files}\nfolders was : {num_folders}")
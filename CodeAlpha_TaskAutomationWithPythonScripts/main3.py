import os
import shutil
source_folder = "images"
destination_folder = "JPG_Files"
if not os.path.exists(source_folder):
    os.mkdir(source_folder)
if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)
files = os.listdir(source_folder)
moved_count = 0

for file in files:
    if file.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)
        moved_count += 1

        print(f"Moved: {file}")
if moved_count == 0:
    print("No JPG files found.")
else:
    print(f"\nSuccessfully moved {moved_count} JPG file(s)!")
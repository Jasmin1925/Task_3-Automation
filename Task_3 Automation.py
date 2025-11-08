import os
import shutil
source_folder = "C:/Users/91917/OneDrive/Desktop/Nature images"
destination_folder = "C:/Users/91917/OneDrive/Desktop/Nature 2"
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f"Created folder: {destination_folder}")
count = 0
for file_name in os.listdir(source_folder):
    if file_name.lower().endswith(".jpg"):
        source = os.path.join(source_folder, file_name)
        destination = os.path.join(destination_folder, file_name)
        shutil.move(source, destination)
        print(f" Moved: {file_name}")
        count += 1
if count == 0:
    print("\nNo .jpg files found in the source folder.")
else:
    print(f"\nSuccessfully moved {count} .jpg files to '{destination_folder}'")

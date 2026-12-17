import os
import shutil

downloads_folder = "/tmp/test_downloads"
folder = {
    ".pdf": "pdf.files",
    ".jpg": "jpg.files",
    ".zip": "zip.files",
}

for filename in os.listdir(downloads_folder):
    file_path = os.path.join(downloads_folder, filename)
    if os.path.isfile(file_path):
        _, file_extension = os.path.splitext(filename)
        extension = file_extension.lower()
        if extension in folder:
            dest_folder = os.path.join(downloads_folder, folder[extension])
            os.makedirs(dest_folder, exist_ok=True)
            dest_path = os.path.join(dest_folder, filename)
            shutil.move(file_path, dest_path)
            print(f"Moved {filename} to {folder[extension]}")

print("Files organized successfully")

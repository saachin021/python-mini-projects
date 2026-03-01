import os
import shutil

# Folder you want to organize (change this path)
SOURCE_FOLDER = os.path.expanduser("~/Downloads")

# File type mapping
FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"]
}

def organize_files():
    if not os.path.exists(SOURCE_FOLDER):
        print("Source folder does not exist.")
        return

    for filename in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, filename)

        if os.path.isfile(file_path):
            moved = False

            for folder_name, extensions in FILE_TYPES.items():
                if filename.lower().endswith(tuple(extensions)):
                    dest_folder = os.path.join(SOURCE_FOLDER, folder_name)
                    os.makedirs(dest_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(dest_folder, filename))
                    print(f"Moved: {filename} → {folder_name}")
                    moved = True
                    break

            if not moved:
                other_folder = os.path.join(SOURCE_FOLDER, "Others")
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, filename))
                print(f"Moved: {filename} → Others")

if __name__ == "__main__":
    organize_files()
    print("✅ File organization complete!")
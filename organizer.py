# This is a smart file organizer which organizes your files into folders

# Libraries used
import os
import shutil

# Classificatiion of different file types based on there extensions.
FILE_TYPES ={
    "Images" : [".jpg", ".jpeg", ".gif", ".png"],
    "Documents": [".pdf", ".doc", "docx", ".csv", ".json", ".txt", ".xlsx", ".ppt", ".word", ".wordx", ".html"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Zips": [".zip"],
}

# This function checks for the extensions in the folder path you provided and then divided them and if there are files which have extensions not listed above then they are transfered to "Other" Folder.
def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize_folder(folder_path):
    if not os.path.isdir(folder_path): # Checks for the folders existance and if not then prints it does not exist
        print("Path does not exist.")
        return

    for item in os.listdir(folder_path):  # Checks every single item/file with its extension
        item_path = os.path.join(folder_path, item)  # It get the full path of the item

        if os.path.isfile(item_path):  # To skip folders 
            ext = os.path.splitext(item)[1]
            category = get_category(ext)   # To get which extension item goes to which folder

            category_path = os.path.join(folder_path, category)
            os.makedirs(category_path, exist_ok=True)   # To build folders and path if they don't exist 

            destination = os.path.join(category_path, item)  # Final loction of the sorted item

            if not os.path.exists(destination):  # Use to prevent data loss and to have no overwriting to happen
                shutil.move(item_path, destination)   # Moves files physically, it handels renaming as well
                print(f"Moved: {item} to {category}/")
            else:
                print(f"skipped (already exists):  {item}")  # to get feedback and success confirmations.

# Main loop
if __name__ == "__main__":
    print("Smart File Organizer")
    print("Paste the FULL folder path you want to organize.")
    print("Example (Windows): C:\\Users\\Name\\Downloads")
    print("Example (Mac/Linux): /Users/name/Downloads\n")   # Examples for all users

    while True:
        user_input = input("Folder path: ").strip().strip('"')   # When user give a viable folder path
        target_folder = os.path.abspath(user_input)

        if os.path.isdir(target_folder):
            print(f"\n Folder found: {target_folder}\n")
            organize_folder(target_folder)
            break                                                # If its viable then the script works 
        else:
            print("Invalid folder path. Please try again.\n")    # If it doesn't the the error message is printed.



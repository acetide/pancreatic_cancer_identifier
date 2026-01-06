import os

folder_path = r".\RickH"
files = os.listdir(folder_path)
files.sort()

# Loop through files and rename them
for i, filename in enumerate(files, start=1):
    # Get the file extension
    ext = os.path.splitext(filename)[1]  # keeps .txt, .jpg, etc.
    
    # Create new filename
    new_name = f"HealthyRick{i}{ext}"
    
    # Full paths
    old_path = os.path.join(folder_path, filename)
    new_path = os.path.join(folder_path, new_name)
    
    # Rename the file
    os.rename(old_path, new_path)

print("Renaming complete!")

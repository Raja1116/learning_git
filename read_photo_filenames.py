import os

# Define the folder path
folder_path = r"C:\Users\madis\Downloads\pic1photography_photos_2026-02-04_1337\fav"

# Define the output text file path (saves in the same folder)
output_file = os.path.join(folder_path, "photo_filenames.txt")

try:
    # Get all files in the folder
    files = os.listdir(folder_path)
    
    # Filter only files (not directories)
    photo_files = [f for f in files if os.path.isfile(os.path.join(folder_path, f))]
    
    # Sort the filenames alphabetically
    photo_files.sort()
    
    # Write filenames to text file
    with open(output_file, 'w', encoding='utf-8') as f:
        for filename in photo_files:
            f.write(filename + '\n')
    
    print(f"Success! Found {len(photo_files)} files.")
    print(f"Filenames saved to: {output_file}")
    print("\nFirst few filenames:")
    for i, filename in enumerate(photo_files[:10]):  # Show first 10
        print(f"  {filename}")
    if len(photo_files) > 10:
        print(f"  ... and {len(photo_files) - 10} more")
        
except FileNotFoundError:
    print(f"Error: Folder not found at {folder_path}")
    print("Please check if the path is correct.")
except Exception as e:
    print(f"An error occurred: {e}")

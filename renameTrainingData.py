import os


def rename_files(directory, newFileName, suffix):
    # Loop over the files in the directory
    counter = 0
    for filename in os.listdir(directory):
        # Create the full file path
        old_file_path = os.path.join(directory, filename)

        # Create the full new file path
        new_file_path = os.path.join(
            directory, newFileName + str(counter) + "." + suffix
        )

        # Rename the file
        os.rename(old_file_path, new_file_path)

        print(f"Renamed: {filename} to {new_file_path}")

        counter += 1


# Rename the files in the directory
rename_files("datasets/labeledFingers/train/images", "training", "jpg")
rename_files("datasets/labeledFingers/train/labels", "training", "txt")

# Rename the files in the directory
rename_files("datasets/labeledFingers/valid/images", "validation", "jpg")
rename_files("datasets/labeledFingers/valid/labels", "validation", "txt")

# Rename the files in the directory
rename_files("datasets/labeledFingers/test/images", "test", "jpg")
rename_files("datasets/labeledFingers/test/labels", "test", "txt")

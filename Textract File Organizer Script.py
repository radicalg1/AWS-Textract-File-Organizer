import os
import zipfile
import re

# Directory containing your zip files
zip_dir = r'C:\Users\carterd\Downloads\HET PMA Supplement 089.zip'
# Directory where you want to extract and save your files
extract_dir = r'C:\Users\carterd\Documents\HET089'

# Ensure the extract directory exists
os.makedirs(extract_dir, exist_ok=True)

# Function to extract the relevant numbers for sorting from the filename
def extract_numbers(filename):
    match = re.findall(r'\d+', filename)
    return list(map(int, match)) if match else [0]

# Get the list of zip files and sort them
zip_files = sorted(os.listdir(zip_dir), key=extract_numbers)

# Initialize a counter for renaming files
file_counter = 1

# Log file to track the extraction process
log_file_path = os.path.join(extract_dir, 'extraction_log.txt')
with open(log_file_path, 'w') as log_file:
    # Iterate through each sorted zip file in the directory
    for zip_filename in zip_files:
        if zip_filename.endswith('.zip'):
            zip_path = os.path.join(zip_dir, zip_filename)
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                for file in zip_ref.namelist():
                    if file.endswith('.csv'):
                        # Construct a new file name
                        new_filename = f'table-{file_counter}.csv'
                        new_file_path = os.path.join(extract_dir, new_filename)
                        
                        # Extract and rename the file
                        with zip_ref.open(file) as source_file:
                            with open(new_file_path, 'wb') as target_file:
                                target_file.write(source_file.read())
                        
                        # Log the extraction process
                        log_file.write(f"Extracted {file} from {zip_filename} to {new_filename}\n")
                        
                        file_counter += 1

print(f"Extracted and organized {file_counter - 1} files.")

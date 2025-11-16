import os
import shutil
from datetime import datetime

# Dossiers d’origine
cleaned_path = "../data/cleaned/student_stress_clean.csv"
anonymized_path = "../data/anonymized/student_stress_anonymized.csv"
parquet_path = "../data/final/student_stress.parquet"

# Dossier de destination
archive_folder = "../data/archive"
if not os.path.exists(archive_folder):
    os.makedirs(archive_folder)

# Sous-dossier avec date
date_folder = datetime.now().strftime("%Y-%m-%d")
destination = os.path.join(archive_folder, date_folder)

if not os.path.exists(destination):
    os.makedirs(destination)

# Fichiers à archiver
files_to_copy = [cleaned_path, anonymized_path, parquet_path]

for file in files_to_copy:
    if os.path.exists(file):
        shutil.copy(file, destination)

print("✅ Archivage terminé !")
print(f"Fichiers copiés dans : {destination}")

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

# Détermination automatique du dossier "mini projet data management"
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

csv_path = os.path.join(base_dir, "data", "cleaned", "student_stress_clean.csv")
parquet_path = os.path.join(base_dir, "data", "final", "student_stress.parquet")

print("📌 Chemin CSV :", csv_path)
print("📌 Chemin Parquet :", parquet_path)

df = pd.read_csv(csv_path)

table = pa.Table.from_pandas(df)
pq.write_table(table, parquet_path, compression="snappy")

print("\n✅ Parquet généré avec succès !")

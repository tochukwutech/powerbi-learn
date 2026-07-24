import kaggle
import os
import glob
import pandas as pd

def download_kaggle_dataset(dataset_slug, download_path="data/"):
    os.makedirs(download_path, exist_ok=True)

    kaggle.api.dataset_download_files(
        dataset_slug,
        path=download_path,
        unzip=True
    )

    print(f"Downloaded and extracted to {download_path}")

    csv_files = glob.glob(os.path.join(download_path, "**/*.csv"), recursive=True)
    print("CSV files found:")
    for f in csv_files:
        print(" -", f)

    return csv_files


if __name__ == "__main__":
    slug = "chadwambles/supermarket-sales"
    csv_files = download_kaggle_dataset(slug)

    if csv_files:
        df = pd.read_csv(csv_files[0])
        print(df.shape)
        print(df.head())
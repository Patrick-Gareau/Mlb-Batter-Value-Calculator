import pandas as pd
import os
import zipfile

def read_lahman_csv(data_dir, filename):
    file_path = os.path.join(data_dir, filename)
    if os.path.exists(file_path):
        return pd.read_csv(file_path)

    zip_path = os.path.join(data_dir, "lahman_1871-2025_csv.zip")
    inside_zip_path = f"lahman_1871-2025_csv/{filename}"
    with zipfile.ZipFile(zip_path) as lahman_zip:
        with lahman_zip.open(inside_zip_path) as csv_file:
            return pd.read_csv(csv_file)

def load_data(data_dir="data"):

    # Load the three CSV files into DataFrames
    batting = read_lahman_csv(data_dir, "Batting.csv")
    salaries = read_lahman_csv(data_dir, "Salaries.csv")
    people = read_lahman_csv(data_dir, "People.csv")

    batting = batting.rename(columns={
        "playerID": "player_id",
        "yearID": "year",
        "teamID": "team_id",
        "AB": "ab",
        "H": "h",
        "HR": "hr",
        "BB": "bb",
        "SO": "so",
        "HBP": "hbp",
        "SF": "sf",
        "2B": "double",
        "3B": "triple",
    })
    salaries = salaries.rename(columns={
        "playerID": "player_id",
        "yearID": "year",
    })
    people = people.rename(columns={
        "playerID": "player_id",
        "nameFirst": "name_first",
        "nameLast": "name_last",
    })

    # Salaries only go back to 1985, so filter batting to match
    batting = batting[batting["year"] >= 1985]

    # Keep only the necessary columns
    batting = batting[["player_id", "year", "team_id", "ab", "h", "hr", "bb", "so", "hbp", "sf", "double", "triple"]]
    salaries = salaries[["player_id", "year", "salary"]]
    people = people[["player_id", "name_first", "name_last"]]

    # Merge batting stats with salary data
    merged = pd.merge(batting, salaries, on=["player_id", "year"], how="inner")

    # Merge in player names
    merged = pd.merge(merged, people, on="player_id", how="left")

    # Create a full name column
    merged["name"] = merged["name_first"] + " " + merged["name_last"]

    # Drop any rows with missing values
    merged = merged.dropna()

    return merged


if __name__ == "__main__":
    df = load_data()
    print(f"Loaded {len(df)} rows of data")
    print(df.head())

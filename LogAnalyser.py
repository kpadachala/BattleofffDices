import pandas as pd
import csv
import os

class LogAnalyser:
    def __init__(self):
        self.data = []
        self.player_names = []
        self.df = pd.DataFrame()

    def load_bod_file(self, filename):
        # Detect file type automatically
        if not os.path.exists(filename):
            raise FileNotFoundError(f"{filename} not found.")

        if filename.endswith(".csv"):
            self._load_csv(filename)
        else:
            self._load_txt(filename)

    def _load_csv(self, filename):
        rows = []
        with open(filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                player = row["player"]
                try:
                    total = int(row["sum"])
                except ValueError:
                    total = 0
                round_no = int(row["round"])
                rows.append({"Round": round_no, player: total})
                if player not in self.player_names:
                    self.player_names.append(player)

        df = pd.DataFrame(rows)
        self.df = df.groupby("Round").sum(numeric_only=True)
        self.df.index.name = "Round"

    def _load_txt(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line in lines:
            try:
                _, rolls_part = line.strip().split(":", 1)
            except ValueError:
                continue

            rolls_dict = {}
            for part in rolls_part.split(","):
                part = part.strip()
                if " rolled " in part:
                    name, _, roll = part.partition(" rolled ")
                    try:
                        rolls_dict[name] = int(roll)
                    except ValueError:
                        continue
                    if name not in self.player_names:
                        self.player_names.append(name)
            self.data.append(rolls_dict)

        self.df = pd.DataFrame(self.data, columns=self.player_names)
        self.df.index += 1
        self.df.index.name = "Round"


if __name__ == "__main__":
    mylog = LogAnalyser()

    # Try both files (choose whichever exists)
    txt_path = "C:/Users/polaw/OneDrive/DS2006_INTRODUCTION-TODATA-SCIENCE/LAB-12/results.txt"
    csv_path = "C:/Users/polaw/OneDrive/DS2006_INTRODUCTION-TODATA-SCIENCE/LAB-13/results.csv"

    if os.path.exists(csv_path):
        mylog.load_bod_file(csv_path)
        print("Loaded Lab 13 results (CSV).")
    else:
        mylog.load_bod_file(txt_path)
        print("Loaded Lab 12 results (TXT).")

    print("\n---- Task 10 Output: mylog.df.describe() ----")
    print(mylog.df.describe())

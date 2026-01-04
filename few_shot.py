import os
import json
import pandas as pd


class FewShotPosts:
    def __init__(self, file_path="data/processespost.json"):
        self.df = None
        self.unique_tags = None

        base_dir = os.path.dirname(os.path.abspath(__file__))
        full_path = os.path.join(base_dir, file_path)

        self.load_posts(full_path)

    def load_posts(self, file_path):
        with open(file_path, encoding="utf-8") as f:
            posts = json.load(f)

        self.df = pd.json_normalize(posts)

        # categorize length
        self.df["length"] = self.df["line_count"].apply(self.categorize_length)

        # collect unique tags
        all_tags = self.df["tags"].sum()
        self.unique_tags = list(set(all_tags))

    def categorize_length(self, line_count):
        if line_count < 5:
            return "Short"
        elif 5 <= line_count <= 10:
            return "Medium"
        else:
            return "Long"

    def get_filtered_posts(self, length, language, tag):
        df_filtered = self.df[
            (self.df["tags"].apply(lambda tags: tag in tags)) &
            (self.df["language"] == language) &
            (self.df["length"] == length)
        ]
        return df_filtered.to_dict(orient="records")

    def get_tags(self):
        return self.unique_tags

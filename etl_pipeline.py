import yaml
import pandas as pd


file_path = "./data/raw/1485779.yaml"

with open(file_path, "r") as file:
    match_data = yaml.safe_load(file)

print("The main branches of this YAML file are: ")
print(match_data.keys())
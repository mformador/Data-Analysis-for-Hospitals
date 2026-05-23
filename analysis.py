import pandas as pd

pd.set_option("display.max_columns", 8)
for hospital in ("general", "prenatal", "sports"):
    print(pd.read_csv(f"test/{hospital}.csv").head(20))
import pandas as pd


def find_classes(courses: pd.DataFrame) -> pd.DataFrame:
    
    group = courses.groupby("class")
    new = group.count()

    new = new[new["student"] >= 5]
    return new.reset_index()[["class"]]
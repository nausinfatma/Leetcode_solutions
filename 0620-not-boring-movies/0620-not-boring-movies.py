import pandas as pd

def not_boring_movies(cinema: pd.DataFrame) -> pd.DataFrame:
    
    good = cinema[(cinema["id"] % 2 != 0) & (cinema["description"] != "boring")]

    return good.sort_values(by="rating", ascending=False)
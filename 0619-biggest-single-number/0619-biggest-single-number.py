import pandas as pd

def biggest_single_number(my_numbers: pd.DataFrame) -> pd.DataFrame:
    
    cnt = my_numbers.assign(count=1).groupby("num").count()

    single = cnt[cnt["count"] == 1]

    if single.empty:
        return pd.DataFrame({"num": [None]})

    return pd.DataFrame({"num": [single.index.max()]})
      
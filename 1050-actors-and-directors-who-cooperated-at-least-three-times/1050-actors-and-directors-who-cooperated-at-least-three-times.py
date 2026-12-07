import pandas as pd

def actors_and_directors(actor_director: pd.DataFrame) -> pd.DataFrame:

    grouped = actor_director.groupby(["actor_id", "director_id"]).count()
    result = grouped[grouped["timestamp"] >= 3]

    return result.reset_index()[["actor_id", "director_id"]]
    

import pandas as pd

def big_countries(world: pd.DataFrame) -> pd.DataFrame:
    
    big = {
        "name" : [],
        "population" : [],
        "area" : []
    }

    big = pd.DataFrame(big)

    for _, x in world.iterrows():
        if x["area"] >= 3000000 or x["population"] >= 25000000:
            new = pd.DataFrame([{
                "name" : x["name"],
                "population" : x["population"],
                "area" : x["area"]

            }])

            big = pd.concat([big, new])

    return big
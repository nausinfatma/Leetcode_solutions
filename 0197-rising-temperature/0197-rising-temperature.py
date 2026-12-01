import pandas as pd

def rising_temperature(weather: pd.DataFrame) -> pd.DataFrame:
    ans = []
    
    
    for i, x in weather.iterrows():

        yesterday = x["recordDate"] - timedelta(days=1)

        prev = weather[weather["recordDate"] == yesterday]

        if not prev.empty:
            if x["temperature"] > prev.iloc[0]["temperature"]:
                ans.append(x["id"])

        prev = x["temperature"]

    return pd.DataFrame({"id": ans})

        

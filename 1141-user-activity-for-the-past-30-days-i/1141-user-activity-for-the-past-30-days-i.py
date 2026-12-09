import pandas as pd

def user_activity(activity: pd.DataFrame) -> pd.DataFrame:
    
    start = "2019-06-28"
    end = "2019-07-27"

    filtered = activity[
        (activity["activity_date"] >= start) &
        (activity["activity_date"] <= end)
    ]

    ans = filtered.groupby("activity_date")["user_id"].nunique()

    return ans.reset_index(name="active_users").rename(
        columns={"activity_date": "day"}
    )
import pandas as pd

def employee_bonus(employee: pd.DataFrame, bonus: pd.DataFrame) -> pd.DataFrame:
    
    ans = []

    for _, x in employee.iterrows():

        if x["empId"] in bonus["empId"].values:
            b = bonus[bonus["empId"] == x["empId"]]["bonus"].values[0]

            if b < 1000:
                ans.append({"name": x["name"], "bonus": b})

        else:
            ans.append({"name": x["name"], "bonus": None})

    return pd.DataFrame(ans)

import pandas as pd

def triangle_judgement(triangle: pd.DataFrame) -> pd.DataFrame:
    
    ans = []

    for _, a in triangle.iterrows():

        each = [a["x"], a["y"], a["z"]]
        each.sort()
        if each[0] + each[1] > each[-1]:
            ans.append("Yes")

        else:
            ans.append("No")

    triangle["triangle"] = ans

    return triangle
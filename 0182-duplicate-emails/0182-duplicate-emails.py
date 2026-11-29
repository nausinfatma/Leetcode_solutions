import pandas as pd

def duplicate_emails(person: pd.DataFrame) -> pd.DataFrame:
    counts = person["email"].value_counts()

    ans = counts[counts > 1].index

    return pd.DataFrame({"Email": ans})
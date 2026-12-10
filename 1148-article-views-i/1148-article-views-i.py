import pandas as pd

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    
    new = views[views["author_id"] == views["viewer_id"]]
    new = new.sort_values(by="author_id")

    ans = pd.DataFrame(new[["author_id"]])
    ans = ans.drop_duplicates(subset="author_id")
    return ans.rename(columns={
        "author_id" : "id"
    })
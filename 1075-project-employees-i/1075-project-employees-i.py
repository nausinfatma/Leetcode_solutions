import pandas as pd

def project_employees_i(project: pd.DataFrame, employee: pd.DataFrame) -> pd.DataFrame:
    
    mrgd = project.merge(employee, on="employee_id")

    group = mrgd.groupby("project_id")
    mn = group["experience_years"].mean().round(2)

    return mn.reset_index(name="average_years")

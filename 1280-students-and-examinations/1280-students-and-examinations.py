import pandas as pd

def students_and_examinations(students: pd.DataFrame, subjects: pd.DataFrame, examinations: pd.DataFrame) -> pd.DataFrame:
    result = pd.merge(
        left=pd.merge(students, subjects, how='cross'),
        right=examinations.groupby(
            ['student_id', 'subject_name']
        ).size().reset_index(name='attended_exams'),
        how='left',
        on=['student_id', 'subject_name']
    )

    result = result.fillna({'attended_exams': 0})

    return result[
        ['student_id', 'student_name', 'subject_name', 'attended_exams']
    ].sort_values(
        by=['student_id', 'subject_name']
    )
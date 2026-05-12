import pandas as pd
import seaborn as sns

income_data = {
    'Age': [25, 30, 35, 40, 45],
    'Income': [30000, 45000, 50000, 65000, 70000],
    'Age_Group': ['Young', 'Young', 'Middle', 'Middle', 'Middle']
}

df_inc = pd.DataFrame(income_data)

print(df_inc.groupby('Age_Group')['Income'].agg(
    ['mean', 'median', 'std']
))

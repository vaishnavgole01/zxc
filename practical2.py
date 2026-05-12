import pandas as pd
import numpy as np

data = {
    'Student_ID': [1,2,3,4,5,6,7,8,9,10],
    'Maths': [85, 92, np.nan, 45, 78, 150, 88, 76, -5, 95],
    'Science': [80, 85, 70, np.nan, 75, 95, 89, 300, 65, 88],
    'English': [78, 82, 88, 90, np.nan, 85, 87, 92, 79, 84]
}

df = pd.DataFrame(data)

df.fillna(df.mean(numeric_only=True), inplace=True)

print(df)

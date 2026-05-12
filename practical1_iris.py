import pandas as pd
import numpy as np
import seaborn as sns

# Load Iris Dataset
df = sns.load_dataset('iris')

# Display basic information
print("Shape:", df.shape)

print("\nMissing Values:\n")
print(df.isnull().sum())

# Add some missing values manually for practice
df.loc[0:5, 'sepal_length'] = np.nan

# Handle Missing Values
df['sepal_length'] = df['sepal_length'].fillna(
    df['sepal_length'].mean()
)

# Normalization
df['sepal_length_normalized'] = (
    (df['sepal_length'] - df['sepal_length'].min()) /
    (df['sepal_length'].max() - df['sepal_length'].min())
)

# Encoding categorical column
df['species_encoded'] = df['species'].map({
    'setosa': 0,
    'versicolor': 1,
    'virginica': 2
})

print("\nFinal Dataset:\n")
print(df.head())

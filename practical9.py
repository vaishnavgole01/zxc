import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('titanic')

sns.boxplot(x='sex', y='age', data=df)

plt.savefig('viz2.png')

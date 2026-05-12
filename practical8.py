import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('titanic')

sns.countplot(x='survived', data=df)

plt.savefig('viz1.png')

print("Plot saved")

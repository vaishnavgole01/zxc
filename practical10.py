import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('iris')

df.hist()

plt.savefig('viz3.png')

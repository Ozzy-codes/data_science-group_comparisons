import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import scipy.stats
mlb=pd.read_csv('mlb.csv')
print(mlb.head())
print(mlb.shape)
print("\n", mlb.describe())

fig1, ax1 = plt.subplots()
ax1.boxplot([mlb['height']])
ax1.set_ylabel('Height (Inches)')
plt.title('MLB Player Heights')
plt.xticks([1],['Full Population'])
plt.show()

sample1=mlb.sample(n=30,random_state=1)
sample2=mlb.sample(n=30,random_state=2)
sample3=[71,72,73,74,74,76,75,75,75,76,75,77,76,75,77,76,75,76,76,75,75,81,77,75,77,75,77,77,75,75]
print("sample3 len", sample3.__len__())

fig2, ax2 = plt.subplots()
ax2.boxplot([mlb['height'],sample1['height'],sample2['height'],np.array(sample3)])
ax2.set_ylabel('Height (Inches)')
plt.title('MLB Player Heights')
plt.xticks([1,2,3,4],['Full Population','Sample1','Sample2','Sample3'])
plt.show()

print(np.mean(sample1['height']))
print(np.mean(sample2['height']))
print(np.mean(sample3))

# Differences between sample data
alldifferences=[]
for i in range(1000):
    newsample1=mlb.sample(n=30, random_state=i*2)
    newsample2=mlb.sample(n=30, random_state=i*2+1)
    alldifferences.append(newsample1['height'].mean()-newsample2['height'].mean())
print(alldifferences[0:10])

sns.set()
ax=sns.displot(alldifferences).set_titles("Differences between sample means")
plt.xlabel('Difference between means (in)')
plt.ylabel('Relative frequency')
plt.show()

largedifferences=[diff for diff in alldifferences if abs(diff)>=1.6]
print(len(largedifferences))

smalldifferences=[diff for diff in alldifferences if abs(diff)>=0.6]
print(len(smalldifferences))

# Performing Hypothesis Testing - The t-test
print("compare sample 1 to 2",scipy.stats.ttest_ind(sample1['height'], sample2['height']))
print("compare sample 1 to 3",scipy.stats.ttest_ind(sample1['height'], sample3))

# Mann-WHitney U test (Wilcoxo rank-sum test)
print("compare sample 1 to 2",scipy.stats.mannwhitneyu(sample1['height'], sample2['height']))


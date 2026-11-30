import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

c = 3e08 #m/s

data = pd.read_csv('Jpsimumu.csv')

E1 = data['E1']
E2 = data['E2']

px1 = data['px1']
py1 = data['py1']
pz1 = data['pz1']

px2 = data['px2']
py2 = data['py2']
pz2 = data['pz2']

M = (np.sqrt((E1 + E2)**2 - ((px1 + px2) **2 + (py1 + py2)**2 + (pz1 + pz2)**2)))

n, bins, p = plt.hist(M, bins=600, color='gold', alpha=0.5 )
plt.xlabel('Massa invariante', fontsize=16)
plt.ylabel('Conteggi', fontsize=16)
plt.show()
print(bins)

n, bins, p = plt.hist(M, bins=600, color='gold', alpha=0.7 )
plt.xlabel('Massa invariante', fontsize=16)
plt.ylabel('Conteggi', fontsize=16)
plt.xlim(3,3.2)
plt.show()

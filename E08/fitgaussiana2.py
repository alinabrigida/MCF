import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy import optimize

def fg2(x, A1, A2, m, s1, s2, p1, P0):
    return A1*np.exp(-((x-m)**2)/(2*s1**2)) + A2*np.exp(-((x-m)**2)/(2*s2**2)) + p1*x + P0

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

n, bins, p = plt.hist(M, bins=50, color='gold', range = (3,3.2), alpha=0.5)
centri_bin = 0.5*(bins[:-1] + bins[1:])

pstart = np.array([1,1,1,1,1,1,1])
params, params_covariance = optimize.curve_fit(fg2, centri_bin, n, sigma =np.sqrt(n), p0 = [pstart])
print('params', params )
print('params_cov', params_covariance)
print('errori params', np.sqrt(params_covariance.diagonal()))

plt.plot(centri_bin, fg2(centri_bin, params[0], params[1], params[2], params[3], params[4], params[5], params[6]))
plt.xlabel('Massa invariante', fontsize=16)
plt.ylabel('Conteggi', fontsize=16)
plt.show()




fig, ax = plt.subplots(figsize=(12,6))

ax.errorbar(centri_bin, fg2(centri_bin, params[0], params[1], params[2], params[3], params[4], params[5], params[6]), yerr = np.sqrt(n), color = "green")
ax.hist(M, bins= 50, color='gold', range = (3,3.2), alpha=0.5)
ax.set_ylabel('Massa invariante')
ax.set_xlabel('Conteggi')
ax.legend(fontsize = 12)

residui = fg2(centri_bin, params[0], params[1], params[2], params[3], params[4], params[5], params[6]) - n

ins_ax = ax.inset_axes([0.55, 0.55, 0.35, 0.35]) # w.r.t. ax
ins_ax.errorbar(centri_bin, residui, fmt = "o", markersize = 1, color = "royalblue", label = "Residui")
plt.title("Distribuzione Scarto")
ins_ax.set_ylabel('Massa invariante')
ins_ax.set_xlabel('Conteggi')
ins_ax.set_xlim(3,3.2)
ins_ax.legend(fontsize = 12)

chi2 = np.sum(residui**2/n)
print("Chi2 = ", chi2)

plt.show()
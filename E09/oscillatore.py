import numpy as np
import matplotlib.pyplot as plt
import math
import scipy
from scipy import integrate

m_molla  = 0.5 # kg
k_molla  = 3  # N/m
C   = 0.5  # N s/m

gamma  = C / (2 * m_molla)
omega0 = np.sqrt(k_molla/ m_molla)

w_f = 1
def F1(t, w, tau = None):
    return 2*np.sin(w*t)

def F_somma(t, w, tau = None):
    return 2*np.sin(w*t) + np.sin(2*w*t)

def F_tau(t, w, tau):
    return (2*(t/tau)**2)*np.exp(-t/tau)

def drdt_molla(r, t, g, o, f, w, tau=None):
    dxdt = r[1]
    dydt = -2 * g * r[1] - o**2 *r[0] + f(t,w,tau)/m_molla
    return (dxdt, dydt)

funzioni = [F1, F_somma]

for func in funzioni:
    time_vec = np.linspace(0, 10, 100)
    yinit = (0, 0)
    yarr = integrate.odeint(drdt_molla, yinit, time_vec, args=(gamma, omega0, func, w_f))

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.set_title("Oscillatore armonico forzato per", fontsize=16)
    ax.plot(time_vec, func(time_vec, w_f), label="F(t)")
    ax.plot(time_vec, yarr[:, 0], label="x(t)")
    ax.plot(time_vec, yarr[:, 1], label="v(t)")
    ax.legend(fontsize=14)
    ax.grid(True)
    plt.show()

    w_f2 = np.linspace(0.1, 4, 50)
    x_max = []
    for w in w_f2:
        yarr2  = integrate.odeint(drdt_molla, yinit, time_vec, args=(gamma, omega0, func, w))
        x_max.append(np.max(yarr2[:, 0]))

    plt.figure(figsize=(9, 6))
    plt.title("Ampiezza di oscillazione massima rispetto a $w_f$", fontsize=16)
    plt.plot(w_f2, x_max, 'o')
    plt.xlabel("$w_f$", fontsize=14)
    plt.ylabel("Ampiezza massima", fontsize=14)
    plt.grid(True)
    plt.show()

time_vec = np.linspace(0, 10, 100)
yinit = (0, 0)
tau1 = 2
yarr = integrate.odeint(drdt_molla, yinit, time_vec, args=(gamma, omega0, F_tau, w_f, tau1))

fig, ax = plt.subplots(figsize=(9, 6))
ax.set_title("Oscillatore armonico forzato", fontsize=16)
ax.plot(time_vec, F_tau(time_vec, w_f, tau1), label="F(t)")
ax.plot(time_vec, yarr[:, 0], label="x(t)")
ax.plot(time_vec, yarr[:, 1], label="v(t)")
ax.legend(fontsize=14)
ax.grid(True)
plt.show()

tau2 = np.linspace(0.1, 4, 50)
x_max = []
for tau in tau2:
    yarr2  = integrate.odeint(drdt_molla, yinit, time_vec, args=(gamma, omega0, F_tau, w_f, tau))
    x_max.append(np.max(yarr2[:, 0]))

plt.figure(figsize=(9, 6))
plt.title("Ampiezza di oscillazione massima rispetto a $\\tau$", fontsize=16)
plt.plot(tau2, x_max, 'o')
plt.xlabel("$ \\tau$", fontsize=14)
plt.ylabel("Ampiezza massima", fontsize=14)
plt.grid(True)
plt.show()
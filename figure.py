import numpy as np
import matplotlib.pyplot as plt

from months import months

N_deaths = np.loadtxt('Data/deaths.txt')
N_cases = np.loadtxt('Data/cases.txt')

Nk_cases_ME = np.loadtxt('Data/cases-Nk-ME.txt')
Nk_cases_SD = np.loadtxt('Data/cases-Nk-SD.txt')

Nk_deaths_ME = np.loadtxt('Data/deaths-Nk-ME.txt')
Nk_deaths_SD = np.loadtxt('Data/deaths-Nk-SD.txt')

T = len(N_deaths)

year = 2020
month = 7
day = 2

fig, axs = plt.subplots(2, 1, figsize=(8, 10))

# Deaths
time, time_data, time_f_data = months(
    year, month, day, len(N_deaths)
)

axs[0].plot(time_data, N_deaths, '-b', label='Real')
axs[0].plot(time, Nk_deaths_SD, '.r', label='SD method')
axs[0].plot(time, Nk_deaths_ME, '--g', label='ME method')

axs[0].axvline(time_f_data)

axs[0].grid(True)

axs[0].legend()

axs[0].set_title('Cumulative deaths in Rio de Janeiro')

axs[0].set_ylabel('Cumulative number of deaths')

# Cases
time, time_data, time_f_data = months(
    year, month, day, len(N_cases)
)

axs[1].plot(time_data, N_cases, '-b', label='Real')
axs[1].plot(time, Nk_cases_SD, '.r', label='SD method')
axs[1].plot(time, Nk_cases_ME, '--g', label='ME method')

axs[1].axvline(time_f_data)

axs[1].grid(True)

axs[1].legend()

axs[1].set_title('Cumulative cases in Rio de Janeiro')

axs[1].set_ylabel('Cumulative number of cases')

plt.tight_layout()

plt.savefig('figure.png')

plt.show()

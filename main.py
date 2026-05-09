def calculate_gompertz(a, r, N_first, N_last, T, tt):
    ti = 1
    NIk = np.exp(a + (np.log(N_first) - a) * np.exp(-r * (tt - ti)))
    NFk = np.exp(a + (np.log(N_last) - a) * np.exp(-r * (tt - T)))
    return 0.5 * (NIk + NFk)

import numpy as np
import pandas as pd
import warnings

# Silenciar avisos matemáticos para o terminal ficar limpo
warnings.filterwarnings("ignore")

from gradient_method import gradient_method
from months import months
from print_values import print_values


# Import data
N = np.loadtxt('Data/deaths.txt')

cases_deaths = 'deaths'
method = 'ME'

year = 2020
month = 7
day = 2

ti = 1

T = len(N)

time, time_data, time_f_data = months(year, month, day, T)

# Initial guess
Kk = 1.2 * np.max(N)
ak = np.log(Kk)
rk = (N[-1] - N[0]) / np.sum( N[:-1] * (ak - np.log(N[:-1])) )


# 1. Ajuste Original (Melhor estimativa)
a_best, r_best, R2_best = gradient_method(ak, rk, method, N)
#print(0, R2_best, a_best, r_best)

# Define o vetor de tempo para o ajuste e para a previsão (7 dias extras)
# ti é o dia inicial (1), T é o total de dias de dados, + 7 para a previsão
tt = np.arange(ti, T + 8)
Nk_best = calculate_gompertz(a_best, r_best, N[0], N[-1], T, tt) # Função auxiliar abaixo


# 2. Configuração do Bootstrap
num_bootstrap = 500  
residuos = N - Nk_best[:T] 

bootstrap_results = []

#print("\nIniciando Bootstrapping para cálculo de incerteza...")

for i in range(num_bootstrap):
    residuos_resampled = np.random.choice(residuos, size=len(residuos), replace=True)
    N_synthetic = Nk_best[:T] + residuos_resampled
    N_synthetic = np.sort(np.maximum(N_synthetic, 0)) 
    
    # ---Chute inicial com leve ruído para evitar colapso ---
    # Isso força o gradiente a recalcular o caminho para cada amostra
    ak_jump = a_best * (1 + np.random.uniform(-0.01, 0.01))
    rk_jump = r_best * (1 + np.random.uniform(-0.01, 0.01))

    try:
        # Usamos os parâmetros perturbados e o método 'ME' para maior estabilidade
        a_b, r_b, R2_b = gradient_method(ak_jump, rk_jump, method, N_synthetic)
        
        if not np.isnan(a_b) and not np.isinf(a_b):
            r0_b = np.exp(r_b * 14)
            bootstrap_results.append([a_b, r_b, r0_b])
    except:
        continue
#    print(i+1,R2_b,a_b, r_b)
    
                
# 3. Processar Resultados (Intervalos de Confiança de 95%)
results_array = np.array(bootstrap_results)
# Percentis 2.5 e 97.5 para IC de 95%
ic_a = np.percentile(results_array[:, 0], [2.5, 97.5])
ic_r = np.percentile(results_array[:, 1], [2.5, 97.5])
ic_r0 = np.percentile(results_array[:, 2], [2.5, 97.5])

# 4. Saída formatada
print("-" * 30)
print(f"RESULTADOS COM INCERTEZA (Method: {method})")
print(f"K: {np.exp(a_best):.0f} [IC 95%: {np.exp(ic_a[0]):.0f} - {np.exp(ic_a[1]):.0f}]")
print(f"r: {r_best:.4f} [IC 95%: {ic_r[0]:.4f} - {ic_r[1]:.4f}]")
print(f"R0 (14d): {np.exp(r_best*14):.4f} [IC 95%: {ic_r0[0]:.4f} - {ic_r0[1]:.4f}]")
print("-" * 30)

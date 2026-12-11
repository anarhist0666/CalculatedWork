import numpy as np

# параметры и шаг расчета h 
R = 2
L = 0.1
C = 0.01
U = 10
q0 = 0
I0 = 0
t_max = 2

steps = [0.004, 0.002, 0.001]

# для разных h 
# сетка и начальные условия 
for h in steps:
    n = int(round(t_max / h))
    t = np.zeros(n + 1)
    q = np.zeros(n + 1)
    I = np.zeros(n + 1)
    Uc = np.zeros(n + 1)

    q[0] = q0
    I[0] = I0
    Uc[0] = q0 / C

    # численный расчет 
    for i in range(n):
        t[i + 1] = t[i] + h
        q[i + 1] = q[i] + h * I[i]
        I[i + 1] = I[i] + h * (U - R * I[i] - q[i] / C) / L
        Uc[i + 1] = q[i + 1] / C

    # аналитический метод расчета
    q_ex = 0.1 - 0.1 * np.exp(-10 * t) * (np.cos(30 * t) + (1 / 3) * np.sin(30 * t))
    I_ex = (10 / 3) * np.exp(-10 * t) * np.sin(30 * t)
    Uc_ex = q_ex / C

    # максимальная ошибка
    err_I = np.max(np.abs(I - I_ex))
    err_Uc = np.max(np.abs(Uc - Uc_ex))
    print(f"Шаг h={h}: макс. ошибка по току = {err_I:.5f} А, по напряжению = {err_Uc:.5f} В")
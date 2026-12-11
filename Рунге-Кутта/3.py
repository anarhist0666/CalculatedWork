import numpy as np

# исходные параметры 
R = 2
L = 0.1
C = 0.01
U = 10
q0 = 0
I0 = 0
t_max = 2

steps = [0.004, 0.002, 0.001]

# скорости изменения заряда и тока
def rhs(q_val, I_val):
    return I_val, (U - R * I_val - q_val / C) / L

# для разных h
for h in steps:
    n = int(round(t_max / h))
    t = np.zeros(n + 1)
    q = np.zeros(n + 1)
    I = np.zeros(n + 1)
    Uc = np.zeros(n + 1)

    q[0] = q0
    I[0] = I0
    Uc[0] = q0 / C

    # численное решение 
    for i in range(n):
        k1_q, k1_I = rhs(q[i], I[i])
        k2_q, k2_I = rhs(q[i] + 0.5 * h * k1_q, I[i] + 0.5 * h * k1_I)
        k3_q, k3_I = rhs(q[i] + 0.5 * h * k2_q, I[i] + 0.5 * h * k2_I)
        k4_q, k4_I = rhs(q[i] + h * k3_q, I[i] + h * k3_I)

        t[i + 1] = t[i] + h
        q[i + 1] = q[i] + (h / 6.0) * (k1_q + 2 * k2_q + 2 * k3_q + k4_q)
        I[i + 1] = I[i] + (h / 6.0) * (k1_I + 2 * k2_I + 2 * k3_I + k4_I)
        Uc[i + 1] = q[i + 1] / C

    # аналитическое решение
    q_ex = 0.1 - 0.1 * np.exp(-10 * t) * (np.cos(30 * t) + (1 / 3) * np.sin(30 * t))
    I_ex = (10 / 3) * np.exp(-10 * t) * np.sin(30 * t)
    Uc_ex = q_ex / C

    # максимальная погрешность
    err_I = np.max(np.abs(I - I_ex))
    err_Uc = np.max(np.abs(Uc - Uc_ex))
    print(f"Шаг h={h}: макс. ошибка РК4 по току = {err_I:.3e} А, по напряжению = {err_Uc:.3e} В")
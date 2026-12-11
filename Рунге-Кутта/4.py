import numpy as np
import matplotlib.pyplot as plt

# исходные параметры 
R_base = 2
L_base = 0.1
C_base = 0.01
U = 10
q0_base = 0
I0_base = 0
t_max = 2
h = 0.001

# функция расчёта методом РК4 для любых параметров цепи
def run_rk4(R, L, C, q0, I0):
    n = int(round(t_max / h))
    t = np.zeros(n + 1)
    q = np.zeros(n + 1)
    I = np.zeros(n + 1)
    Uc = np.zeros(n + 1)
    q[0] = q0
    I[0] = I0
    Uc[0] = q0 / C

    def rhs(q_val, I_val):
        return I_val, (U - R * I_val - q_val / C) / L

    for i in range(n):
        k1_q, k1_I = rhs(q[i], I[i])
        k2_q, k2_I = rhs(q[i] + 0.5 * h * k1_q, I[i] + 0.5 * h * k1_I)
        k3_q, k3_I = rhs(q[i] + 0.5 * h * k2_q, I[i] + 0.5 * h * k2_I)
        k4_q, k4_I = rhs(q[i] + h * k3_q, I[i] + h * k3_I)

        t[i + 1] = t[i] + h
        q[i + 1] = q[i] + (h / 6.0) * (k1_q + 2 * k2_q + 2 * k3_q + k4_q)
        I[i + 1] = I[i] + (h / 6.0) * (k1_I + 2 * k2_I + 2 * k3_I + k4_I)
        Uc[i + 1] = q[i + 1] / C

    return t, q, I, Uc

# максимальная сила тока при исходных параметрах 
t_b, q_b, I_b, Uc_b = run_rk4(R_base, L_base, C_base, q0_base, I0_base)
idx_max = np.argmax(I_b)
print(f"Задание 3: I_max = {I_b[idx_max]:.4f} А в момент времени t = {t_b[idx_max]:.3f} с")

# влияние R 
plt.figure(figsize=(10, 4))
for r_val in [1, 2, 6.325, 10]:
    t, q, I, Uc = run_rk4(r_val, L_base, C_base, q0_base, I0_base)
    plt.plot(t, Uc, label=f"R = {r_val} Ом")
plt.axhline(10.5, linestyle="--", color="gray")
plt.axhline(9.5, linestyle="--", color="gray")
plt.axvline(0.7, linestyle=":", color="gray")
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Влияние сопротивления R и режимы переходного процесса (метод РК4)")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()

# Влияние L
plt.figure(figsize=(10, 4))
for l_val in [0.05, 0.1, 0.2]:
    t, q, I, Uc = run_rk4(R_base, l_val, C_base, q0_base, I0_base)
    plt.plot(t, Uc, label=f"L = {l_val} Гн")
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Влияние индуктивности L на напряжение на конденсаторе (метод РК4)")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()

# Влияние C
plt.figure(figsize=(10, 4))
for c_val in [0.005, 0.01, 0.02]:
    t, q, I, Uc = run_rk4(R_base, L_base, c_val, q0_base, I0_base)
    plt.plot(t, Uc, label=f"C = {c_val} Ф")
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Влияние ёмкости C на напряжение на конденсаторе (метод РК4)")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()

# подбор R для попадания Uc в диапазон 9.5–10.5 В не позднее 0.7 с
good_R = []
for r_cand in np.linspace(0.5, 50.0, 4951):
    t, q, I, Uc = run_rk4(r_cand, L_base, C_base, q0_base, I0_base)
    after_07 = Uc[t >= 0.7]
    if np.max(Uc) <= 10.5 and np.all((after_07 >= 9.5) & (after_07 <= 10.5)):
        good_R.append(r_cand)

print(f"Задание 5: Подходящий диапазон R (метод РК4): от {min(good_R):.2f} до {max(good_R):.2f} Ом")
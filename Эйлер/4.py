import numpy as np
import matplotlib.pyplot as plt

# параметры и начальные значения
R_base = 2
L_base = 0.1
C_base = 0.01
U = 10
q0_base = 0
I0_base = 0
t_max = 2
h = 0.001

# функция расчета эйлера 
def run_euler(R, L, C, q0, I0):
    n = int(round(t_max / h))
    t = np.zeros(n + 1)
    q = np.zeros(n + 1)
    I = np.zeros(n + 1)
    Uc = np.zeros(n + 1)
    q[0] = q0
    I[0] = I0
    Uc[0] = q0 / C
    for i in range(n):
        t[i + 1] = t[i] + h
        q[i + 1] = q[i] + h * I[i]
        I[i + 1] = I[i] + h * (U - R * I[i] - q[i] / C) / L
        Uc[i + 1] = q[i + 1] / C
    return t, q, I, Uc


# влияние R 
plt.figure(figsize=(10, 4))
for r_val in [1, 2, 10]:
    t, q, I, Uc = run_euler(r_val, L_base, C_base, q0_base, I0_base)
    plt.plot(t, Uc, label=f"R = {r_val} Ом")
plt.axhline(10.5, linestyle="--")
plt.axhline(9.5, linestyle="--")
plt.axvline(0.7, linestyle=":")
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Влияние сопротивления R на напряжение на конденсаторе")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()

# влияние L
plt.figure(figsize=(10, 4))
for l_val in [0.05, 0.1, 0.2]:
    t, q, I, Uc = run_euler(R_base, l_val, C_base, q0_base, I0_base)
    plt.plot(t, Uc, label=f"L = {l_val} Гн")
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Влияние индуктивности L на напряжение на конденсаторе")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()

# влияние C
plt.figure(figsize=(10, 4))
for c_val in [0.005, 0.01, 0.02]:
    t, q, I, Uc = run_euler(R_base, L_base, c_val, q0_base, I0_base)
    plt.plot(t, Uc, label=f"C = {c_val} Ф")
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Влияние ёмкости C на напряжение на конденсаторе")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()

# влияние q0 
plt.figure(figsize=(10, 4))
for q_init in [0, 0.05, 0.12]:
    t, q, I, Uc = run_euler(R_base, L_base, C_base, q_init, I0_base)
    plt.plot(t, Uc, label=f"q0 = {q_init} Кл")
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Влияние начального заряда q0 на напряжение на конденсаторе")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()


# определение максимальной силы тока при исходных параметрах
t_base, q_base, I_base, Uc_base = run_euler(R_base, L_base, C_base, q0_base, I0_base)
idx_max_I = np.argmax(I_base)
print(f"Максимальная сила тока I_max = {I_base[idx_max_I]:.4f} А достигается при t = {t_base[idx_max_I]:.3f} с")

# подбор сопротивления для коридора 9,5 - 10,5 В не позднее 0,7 с.
good_R = []
for r_cand in np.linspace(0.5, 50.0, 4951):
    t, q, I, Uc = run_euler(r_cand, L_base, C_base, q0_base, I0_base)
    after_07 = Uc[t >= 0.7]
    if np.max(Uc) <= 10.5 and np.all((after_07 >= 9.5) & (after_07 <= 10.5)):
        good_R.append(r_cand)

print(f"Подходящий диапазон R: от {min(good_R):.2f} до {max(good_R):.2f} Ом")
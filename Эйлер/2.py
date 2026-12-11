import numpy as np
import matplotlib.pyplot as plt

# параметры и шаг расчета h 
R = 2
L = 0.1
C = 0.01
U = 10
q0 = 0
I0 = 0
t_max = 2
h = 0.001

# сетка и начальные условия 
n = int(t_max / h)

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
q_ex = 0.1 - 0.1 * np.exp(-10 * t) * (np.cos(30 * t) + (1/3) * np.sin(30 * t))
I_ex = (10 / 3) * np.exp(-10 * t) * np.sin(30 * t)
Uc_ex = q_ex / C

# максимальная ошибка
max_err_I = np.max(np.abs(I - I_ex))
max_err_Uc = np.max(np.abs(Uc - Uc_ex))
print(f"Максимальная погрешность по току: {max_err_I:.5f} А")
print(f"Максимальная погрешность по напряжению: {max_err_Uc:.5f} В")

plt.figure(figsize=(10, 9))

# график силы тока
plt.subplot(3, 1, 1)
plt.plot(t, I, label='Метод Эйлера', color='blue')
plt.plot(t, I_ex, '--', label='Аналитическое решение', color='red', alpha=0.8)
plt.ylabel("I, А")
plt.title("Сила тока")
plt.grid()
plt.legend()

# график заряда
plt.subplot(3, 1, 2)
plt.plot(t, q, label='Метод Эйлера', color='green')
plt.plot(t, q_ex, '--', label='Аналитическое решение', color='red', alpha=0.8)
plt.ylabel("q, Кл")
plt.title("Заряд конденсатора")
plt.grid()
plt.legend()

# график напряжения
plt.subplot(3, 1, 3)
plt.plot(t, Uc, label='Метод Эйлера', color='orange')
plt.plot(t, Uc_ex, '--', label='Аналитическое решение', color='red', alpha=0.8)
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Напряжение на конденсаторе")
plt.grid()
plt.legend()

plt.tight_layout()
plt.show()
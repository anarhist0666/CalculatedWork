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

plt.figure(figsize=(10, 8))

# график силы тока
plt.subplot(3, 1, 1)
plt.plot(t, I)
plt.xlabel("t, с")
plt.ylabel("I, А")
plt.title("Сила тока")
plt.grid()

# график заряда
plt.subplot(3, 1, 2)
plt.plot(t, q)
plt.xlabel("t, с")
plt.ylabel("q, Кл")
plt.title("Заряд конденсатора")
plt.grid()

# график напряжения
plt.subplot(3, 1, 3)
plt.plot(t, Uc)
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Напряжение на конденсаторе")
plt.grid()

plt.tight_layout()
plt.show()
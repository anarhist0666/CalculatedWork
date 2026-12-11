import numpy as np
import matplotlib.pyplot as plt

# исходные параметры 
R = 2
L = 0.1
C = 0.01
U = 10
q0 = 0
I0 = 0
t_max = 2
h = 0.001

n = int(round(t_max / h))

# сетка и начальные условия 
t = np.zeros(n + 1)
q = np.zeros(n + 1)
I = np.zeros(n + 1)
Uc = np.zeros(n + 1)

q[0] = q0
I[0] = I0
Uc[0] = q0 / C

# скорости изменения заряда и тока 
def rhs(q_val, I_val):
    dq_dt = I_val
    dI_dt = (U - R * I_val - q_val / C) / L
    return dq_dt, dI_dt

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

# график силы тока 
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, I)
plt.xlabel("t, с")
plt.ylabel("I, А")
plt.title("Сила тока (метод РК4)")
plt.grid()

# график заряда 
plt.subplot(3, 1, 2)
plt.plot(t, q)
plt.xlabel("t, с")
plt.ylabel("q, Кл")
plt.title("Заряд конденсатора (метод РК4)")
plt.grid()

# график напряжения 
plt.subplot(3, 1, 3)
plt.plot(t, Uc)
plt.xlabel("t, с")
plt.ylabel("Uc, В")
plt.title("Напряжение на конденсаторе (метод РК4)")
plt.grid()

plt.tight_layout()
plt.show()
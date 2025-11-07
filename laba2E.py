import numpy as np
import matplotlib.pyplot as plt

# Параметри
f = 610e6  # Частота, Гц
c = 3e8    # Швидкість світла, м/с
lambda_ = c / f  # Довжина хвилі
d = 0.25 * lambda_  # Відстань між елементами (λ/4)
N = 11     # Кількість елементів
theta = np.linspace(-np.pi/2, np.pi/2, 1000)  # Кути в радіанах
theta_deg = np.degrees(theta)

# --- Допоміжний елементний множник для E-площини (типовий напівхвильовий диполь) ---
def element_factor_dipole(th):
    num = np.cos((np.pi/2) * np.sin(th))
    den = np.cos(th)
    out = np.zeros_like(th)
    mask = np.abs(den) > 1e-12
    out[mask] = np.abs(num[mask] / den[mask])
    # обмежимо пік поблизу ±90°, щоб уникнути числових "сплесків"
    return np.minimum(out, 5.0)

# Розрахунок ДС (множник решітки)
psi = (np.pi * d / lambda_) * np.cos(theta)
AF = np.abs(np.sin(N * psi) / (N * np.sin(psi)))

# H-площина: тільки множник решітки
F_H = AF / np.max(AF)

# E-площина: множник решітки × елементний множник диполя
F_E = AF * element_factor_dipole(theta)
F_E = F_E / np.max(F_E)

# --- Побудова графіків окремо (як у твоєму прикладі) ---

# H-plane
plt.figure(figsize=(10, 6))
plt.plot(theta_deg, F_H, label='ДС у площині H')
plt.axhline(y=0.707, color='r', linestyle='--', label='Рівень 0.707')
plt.xlabel('Кут θ, градуси')
plt.ylabel('Нормована амплітуда')
plt.title('Діаграма спрямованості директорної антени (варіант 14) – H')
plt.grid(True)
plt.legend()
plt.show()

# Оцінка ШГП та SLL для H (у стилі прикладу)
half_power_indices_H = np.where(F_H >= 0.707)[0]
theta_half_power_H = theta_deg[half_power_indices_H[[0, -1]]]
beamwidth_H = abs(theta_half_power_H[1] - theta_half_power_H[0])
side_lobe_level_H = np.max(F_H[F_H < 0.707])

print(f"H-площина: Ширина головної пелюстки: {beamwidth_H:.2f} градусів")
print(f"H-площина: Рівень бокових пелюсток: {side_lobe_level_H:.3f}")

# E-plane
plt.figure(figsize=(10, 6))
plt.plot(theta_deg, F_E, label='ДС у площині E')
plt.axhline(y=0.707, color='r', linestyle='--', label='Рівень 0.707')
plt.xlabel('Кут θ, градуси')
plt.ylabel('Нормована амплітуда')
plt.title('Діаграма спрямованості директорної антени (варіант 14) – E')
plt.grid(True)
plt.legend()
plt.show()

# Оцінка ШГП та SLL для E (у стилі прикладу)
half_power_indices_E = np.where(F_E >= 0.707)[0]
theta_half_power_E = theta_deg[half_power_indices_E[[0, -1]]]
beamwidth_E = abs(theta_half_power_E[1] - theta_half_power_E[0])
side_lobe_level_E = np.max(F_E[F_E < 0.707])

print(f"E-площина: Ширина головної пелюстки: {beamwidth_E:.2f} градусів")
print(f"E-площина: Рівень бокових пелюсток: {side_lobe_level_E:.3f}")

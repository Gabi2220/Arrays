import matplotlib.pyplot as plt
import math

x = []
y = []

for angle in range(0, 361):
    x.append(angle)
    radians = math.radians(angle)
    y.append(math.sin(radians))

plt.plot(x, y)
plt.show()

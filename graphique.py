import matplotlib.pyplot as plt

# liste des x
coord_x = [1, 2, 3, 4, 5]
coord_y = [42, 54.6, 7, 54, 88]
coord_y2 = [54,76,21,4,8]
# ceci est un commmentaire
plt.plot(coord_x,coord_y,color="teal", marker="*", linestyle="--")
plt.plot(coord_x,coord_y2,color="olive", marker="o", linestyle="-")
plt.title("Graphique de teste")
plt.xlabel("Axe des x")
plt.ylabel("Axe des y")
plt.legend(["x vs y","x vs y2"])

plt.show()

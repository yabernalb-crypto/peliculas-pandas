import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("peliculas.csv")

resultado = df[["titulo", "genero", "calificacion"]].copy()

resultado["clasica"] = df["anio"] < 1995


def apreciacion(nota):
    if nota >= 8:
        return "Excelente"
    elif nota >= 5:
        return "Buena"
    elif nota >= 3:
        return "Mala"
    else:
        return "Pésima"


resultado["Apreciacion"] = resultado["calificacion"].apply(apreciacion)

resultado.to_csv("peliculas_resultado.csv", index=False)

promedio = resultado.groupby("genero")["calificacion"].mean()
promedio.plot(kind="bar")
plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Calificación promedio")
plt.tight_layout()
plt.savefig("generosCalificaciones.png")
plt.close()

cantidad = resultado["genero"].value_counts()
cantidad.plot(kind="bar")
plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.tight_layout()
plt.savefig("generosCantidad.png")
plt.close()

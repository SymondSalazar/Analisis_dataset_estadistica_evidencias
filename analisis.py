import pandas as pd

# En python si se aceptan las rutas relativas
datos = pd.read_csv("penguins_lter_depurado.csv")

print("---- Info general ----")
print(datos.info())

print("\n---- NA por columna ----")
print(datos.isna().sum())

print("\n---- % NA por columna ----")
print((datos.isna().mean() * 100).round(2))

print("\n---- Filas con algun NA ----")
print(datos.isna().any(axis=1).sum())

print("\n---- Registros duplicados ----")
print(datos.duplicated().sum())

print("\n---- Categorias Species ----")
print(datos["Species"].value_counts())

print("\n---- Categorias Island ----")
print(datos["Island"].value_counts())

print("\n---- Categorias Sex (incluye vacios) ----")
print(datos["Sex"].value_counts(dropna=False))

print("\n---- Tipos de dato por columna ----")
print(datos.dtypes)

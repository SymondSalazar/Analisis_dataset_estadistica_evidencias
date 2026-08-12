# Necesita el paquete readr
library(readr)

# Ruta del archivo
ruta_csv <- "/home/symond/Projects/Estadisticazzzz/penguins_lter_depurado.csv"

# Cargar el dataset
datos <- read_csv(ruta_csv)

# Vista general
str(datos)
summary(datos)

# 1. Valores ausentes (NA) por columna
colSums(is.na(datos))

# Porcentaje de NA por columna
colMeans(is.na(datos)) * 100

# Filas que tienen al menos un NA
sum(!complete.cases(datos))

# 2. Registros duplicados
sum(duplicated(datos))

# 3. Revisar categorías de variables categóricas (para detectar inconsistencias)
table(datos$Species)
table(datos$Island)
table(datos$Sex)

# 4. Revisar tipos de dato de cada columna (formato incorrecto)
sapply(datos, class)

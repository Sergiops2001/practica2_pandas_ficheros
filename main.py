# Reto 1: Carga y lectura en objetos de los dos inputs de ficheros. El programa debe mostrar tanto la
# cabecera como las 10 primeras líneas de datos.
import pandas as pd
import json 

#cargamos el csv 

productos = pd.read_csv('data/productos.csv')
ventas = pd.read_json('data/ventas.json')

print(f"Estos son los 10 primeros productos : \n{productos.head(10)}")
print(f"Estas son las 10 primeras ventas : \n{ventas.head(10)}")

# (Reto2): Generación de un fichero de resultados productos_filtrados.csv de distintas operaciones de
# filtrado y ordenación de elementos que se ubicará en la carpeta resultados
from pathlib import Path
import pandas as pd
# Creamos carpeta resultados y el archivo .csv
archivo = Path('resultados/resultados_productos_filtrados.csv')
archivo.parent.mkdir(exist_ok=True)
archivo.touch()

#cargamos el csv 
productos =  pd.read_csv('data/productos.csv')

productos_filtrados_precio = productos[productos['precio'] < 13] #filtramos nuestros productos por menos de 13 euros 

productos_ordenados = productos_filtrados_precio.sort_values('precio', ascending=False) #ordenamos los productos filtrados en orden descendente de precio

print(f"Los productos menores de 13 euros son: \n{productos_filtrados_precio}")
print(f"Los productos filtrados de manera descendente son : \n{productos_ordenados}")

productos_ordenados.to_csv('resultados/resultados_productos_filtrados.csv', index=False) # mandamos los resultados al archivo creado previamente

# (Reto3): Cálculo de totales sencillos que se mostrarán por pantalla con formateo f-strings.
import pandas as pd 

#cargamos el archivo 
productos = pd.read_csv('data/productos.csv')

#calculo de longitud de productos 
print(f"El numero total de productos es : {len(productos)}")

# calculo de precio medio 
print(f"El precio medio de los productos es: {productos['precio'].mean()} ")

#calculo precio maximo 
print(f"El precio mas alto es: {productos['precio'].max()}")

#calculo de precio minimo
print(f"El precio mas bajo es: {productos['precio'].min()}")


# (Reto4): Uso de librería pandas para realizar análisis sobres los datos de ventas.

import pandas as pd 

#cargamos el archivo 
productos = pd.read_csv('data/productos.csv')
ventas = pd.read_json('data/ventas.json')

# uso de merge para unir Dataframes por el id 
analisis = pd.merge(productos, ventas, left_on='id', right_on='id_producto')
print(f'ver el merge: \n{analisis}')

# calcular importe total precio * unidades
analisis['importe_total'] = analisis['precio'] * analisis['unidades']
# calculo de productos con pocas ventas
analisis['pocas_ventas'] = analisis['unidades'] < 10
print(analisis)

# guardar en resumen_ventas.csv
analisis.to_csv('resultados/resumen_ventas.csv', index=False)


# (Reto5): Creación y control de la carpeta resultados y exportación de ficheros de resultados creados en el resto de retos
from pathlib import Path
import pandas as pd

# Cargar datos
productos = pd.read_csv('data/productos.csv')
ventas = pd.read_json('data/ventas.json')

# Crear carpeta resultados
Path('resultados').mkdir(exist_ok=True)

# Filtrar y ordenar productos caros
productos_filtrados = productos[productos['precio'] > 12].sort_values('precio', ascending=False)

# Guardar archivos
productos_filtrados.to_csv('resultados/productos_filtrados.csv', index=False)

print("Archivos guardados en 'resultados/'")






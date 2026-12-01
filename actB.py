
#Lo que hace la función Numpy.clip es poner un maximo y un minimo a los datos. 
# Por ejemplo, 0 minimmo y 10 maximo. Si dentro de los datos encuentra un nuemro 
# menor a 0 le da el valor 0 y si encuentra un valor mayor que 10 le da el valor 10.
#  
#Lo que hace la función Numpy.rint es convertir los numeros decimales 
# en su numero entero más cercano. Por ejemplo 10,23462 lo convertira en 10. 


import numpy as np

try:
    datos = np.loadtxt("data/cierres.csv", delimiter=",")
except ValueError:
    datos = np.loadtxt("data/cierres.csv", delimiter=",", skiprows=1)

# Recortar valores al rango [95.0, 105.0]
datos_recortados = np.clip(datos, 95.0, 105.0)

# Redondear a céntimos usando numpy.rint (aqui los multiplicamos por 100 para que los decimales se conviertan en enteros,
# luego los redondeamos y finalmente los dividimos por 100 para volver a tener decimales con dos cifras)
datos_redondeados = np.rint(datos_recortados * 100) / 100

# Guardar el resultado en un nuevo CSV con 2 decimales
np.savetxt("data/cierre_aceptable.csv", datos_redondeados, delimiter=",", fmt="%.2f")

print("Archivo 'data/cierre_aceptable.csv' generado correctamente.")
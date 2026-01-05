import matplotlib.pyplot as plt

#datos crudos para aplicar proceso de limpieza
ventas =[3000,"500",None,1000,"error",450,900]

#limpiar y guardar los datos que si se pueden usar

ventas_limpias= []
for v in ventas:
    if isinstance (v,int):
     ventas_limpias.append(v)
     
#verificar si hay datos validos
if len(ventas_limpias)== 0:
       print("no hay datos validos") 
else:
    print("datos para el analisis")        
  #calculo total,minimo,maximo,promedio  
total_ventas= sum(ventas_limpias)
promedio= total_ventas/len (ventas_limpias)
venta_max= max(ventas_limpias)
ventas_min= min(ventas_limpias)
#resultado
print("ventas")
print("total vendidas:",total_ventas)
print("promedio de ventas:",promedio)
print("ventas mas altas:", venta_max)
print("ventas mas bajas:",ventas_min)   

#grafico 

plt.plot(ventas_limpias)
plt.title("ventas limpias")
plt.xlabel("registro")
plt.ylabel("precio")
plt.show()

print("hola mundo") #que hace esta funcion? esta funcion hace que el programa te de un mensaje que en este
#caso es ("hola mundo").


nombre=input("como te llamas?")#input permite la entrada de datos por teclado 
print("hola",nombre)# print te imprime hola,nombre 


palabra=input("escribí un texto")
print("cantidad de letras:",len(palabra))#esta palabra el imprime texto y te dice cuantas cantidad 
#de letras tenes pero tambien te cuenta los espacios que dejas en el texto.

numero=input("ingresa un numero:")#te pide que ingreses un numero por teclado 
numero=int(numero)  #sobre escribe la variable y la combierte en entero 
print("el doble es:",numero*2)#te imprime de resultado cual es el doble de un numero multiplicandolo *2.


numero=float(input("ingrasa un numero decimal:"))
print("redondeado:",round(numero))#tiene varias funciones y esto hace mas cortas las lineas de codigo y el
#round te redondea el numero que ingresas.


#una funcion es una herramienta que resive datos,hace algo y devuelve unn resultado.

#Crear un prgrama que:pida un nombre pida edad en decimal,muestre cuantos carracteres tiene el nombre y 
#muestre la edad redondeada.

nombre=input("como te llamas?")
numero=float(input("ingrasa un tu edad en decimal:"))
print("cantidad de letras:",len(nombre))
numero=print("edad redondeado:",round(numero))


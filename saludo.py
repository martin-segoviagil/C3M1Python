menu =  """ restaourante
1.hamburgesa
2.pizza
3.ensalada
4.salchipapa
5.perro caliente
6.salir

"""
print(menu)

opcion = 0
while opcion != 6:
    opcion = int(input("Ingrese una opción del menú: "))
    if opcion == 1:
        print("Has elegido Hamburguesa")
    elif opcion == 2:
        print("Has elegido Pizza")
    elif opcion == 3:
        print("Has elegido Ensalada")
    elif opcion == 4:
        print("Has elegido Salchipapa")
    elif opcion == 5:
        print("Has elegido Perro Caliente")
    elif opcion == 6:
        print("Gracias por visitar el Restaurante el Buen Sabor. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Por favor, elige una opción del menú.")
    print(menu)
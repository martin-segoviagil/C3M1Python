menu = """ restaurante
1. Hamburguesa  - $20.000  
2. Pizza - $15.000
3. Ensalada - $4.500
4. Salchipapa - $8.000
5. Perro caliente - $12.000
6. salir

"""



opcion = 0
total = 0
while opcion != 6:
    print(menu)
    opcion = int(input("Ingrese una opción del menú: "))
    if opcion == 1:
        print("Has elegido Hamburguesa - $20.000")
        total +=20000
    elif opcion == 2:
        print("Has elegido Pizza - $15.000")
        total += 15000
    elif opcion == 3:
        print("Has elegido Ensalada - $4.500")
        total +=4500
    elif opcion == 4:
        print("Has elegido Salchipapa - $8.000")
        total += 8000
    elif opcion == 5:
        print("Has elegido Perro caliente - $12.000")
        total += 12000
    elif opcion == 6:
        print(f"Tu total para hoy será {total}")
        print("Gracias por visitar el Restaurante el Buen Sabor. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Por favor, elige una opción del menú.")


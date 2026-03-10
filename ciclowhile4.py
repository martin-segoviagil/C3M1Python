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
total_amburgesa = 0
total_pizza = 0
total_ensalada = 0 
total_salchipapa = 0
total_perro_caliente = 0
totala = 0
totalp = 0
totale = 0
totals = 0
totalpc = 0
while opcion != 6:
    print(menu)
    opcion = int(input("Ingrese una opción del menú: "))
    if opcion == 1:
        print("Has elegido Hamburguesa - $20.000")
        total +=20000
        total_amburgesa += 1
        totala += 20000
    elif opcion == 2:
        print("Has elegido Pizza - $15.000")
        total += 15000
        total_pizza +=1
        totalp += 15000
    elif opcion == 3:
        print("Has elegido Ensalada - $4.500")
        total +=4500
        total_ensalada += 1
        totale += 4500
    elif opcion == 4:
        print("Has elegido Salchipapa - $8.000")
        total += 8000
        total_salchipapa += 1
        totals += 8000
    elif opcion == 5:
        print("Has elegido Perro caliente - $12.000")
        total += 12000
        total_perro_caliente += 1
        totalpc += 12000
    elif opcion == 6:
        print(f"Tu total para hoy será {total} ")
        print(f"Tu total proviene de  {total_amburgesa} amburgesas {total_pizza} pizza {total_ensalada} ensalada {total_salchipapa} salchipapas {total_perro_caliente} perro calientes")
        print(f"y todos ellos suman a {totala} por las amburgesas {totalp} por las pizza {totale} por las ensaladas {totals} por las salchipapas {totalpc} por los perros calientes")
        print("Gracias por visitar el Restaurante el Buen Sabor. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Por favor, elige una opción del menú.")

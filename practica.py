
print("=======sistema de monitoreo de presion de neumaticos=============")
telemetria_neumaticos=[]
promedio=0
presion_mas_alta=0
estado=[]
presion=0
while True:
    try:
        posicion_de_neumatico=input("ingrese posicion de neumatico(delantero izq, der, trasero izq, der)")
        posicion_de_neumatico.lower

        if posicion_de_neumatico=="salir":
            break
    except ValueError:
        print("solo puedes ingresar letras en este espacio")
        continue
    try:
        presion=float(input("ingrese la presion en psi "))
        if presion <= 0:
            print("error, es imposible que tenga presion menor a 0 ")
            continue
    except ValueError:
        print("debes ingresar la presion en psi solo con numeros")
        continue
    match presion:
        case 1:
            presion <= 28 
            desinflado+=1
        case 2:
            presion >=34 
            sobreinflado+=1
        case 3:
            seguro+=1
    if desinflado >0:
        estado=="desinflado"
    elif sobreinflado>0:
        estado=="sobreinflado"
    else:
        seguro >0
        estado=="seguro"
    estado_actual={
        "posicion de neumatico": posicion_de_neumatico,
        "presion": presion,
        "estado de neumatico":estado
    }
    telemetria_neumaticos.append(estado_actual)
    for neumatico in telemetria_neumaticos:
        promedio+=1
        total_promedio+=neumatico["presion"]
        if neumatico["presion"]>presion_mas_alta:
            presion_mas_alta=neumatico["presion"]
if len(telemetria_neumaticos)<=0:
    print("no se hicieron registros")
else:

    print("\============resumen final===========")
    print(f"la presion mas alta fue de {presion_mas_alta['presion']} y fue del neumatico {presion_mas_alta['posicion de neumatico']} {promedio/total_promedio:.1f} ")
        


    


 



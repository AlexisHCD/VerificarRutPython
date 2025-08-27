def digito_verificador():
    # Solicitar el RUT al usuario
    print('Ingresar rut')
    rut = int(input())
    
    aux = rut
    i = 2
    suma = 0
    
    print(aux)
    
    # Calcular la suma ponderada
    while aux != 0:
        suma = suma + (aux % 10) * i
        i = i + 1
        if i == 8:
            i = 2
        aux = aux // 10  # División entera (equivalente a trunc)
    
    # Calcular el dígito verificador
    dv = 11 - suma % 11
    print(dv)
    
    # Determinar el dígito verificador final
    if dv == 11:
        dv_final = '0'
        print(f"{rut} - {dv_final}")
    elif dv == 10:
        dv_final = 'K'
        print(f"{rut} - {dv_final}")
    else:
        print(f"{rut} - {dv}")

# Ejecutar la función
if __name__ == "__main__":
    digito_verificador()
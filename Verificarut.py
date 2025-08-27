def calcular_dv_rut(rut):
    """Calcula el dígito verificador de un RUT"""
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

def main():
    while True:
        try:
            # Solicitar el RUT al usuario
            print('Ingresar rut sin puntos ni guion')
            rut = int(input())
            
            # Calcular el dígito verificador
            calcular_dv_rut(rut)
            
            # Preguntar si desea continuar
            print("\n¿Desea consultar otro RUT? (s/n): ", end="")
            respuesta = input().lower()
            
            if respuesta != 's' and respuesta != 'si':
                print("¡Hasta luego!")
                break
                
        except ValueError:
            print("Error: Ingrese solo números")
        except KeyboardInterrupt:
            print("\n¡Hasta luego!")
            break

# Ejecutar el programa
if __name__ == "__main__":
    main()
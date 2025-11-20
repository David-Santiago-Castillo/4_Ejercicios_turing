def Problema_1(cadena_entrada):
    # Configuración inicial
    cinta = list(cadena_entrada)
    cabezal = 0
    estado = 'q0'
    
    # Tabla de transiciones: (estado_actual, caracter_leido) -> (nuevo_estado, escribir, movimiento)
    transiciones = {
        ('q0', '0'): ('q0', '1', 'R'),  # Lee 0, escribe 1, mueve Derecha
        ('q0', '1'): ('q0', '0', 'R'),  # Lee 1, escribe 0, mueve Derecha
        ('q0', 'B'): ('halt', 'B', 'L') # Fin de la cinta
    }
    
    pasos = 0
    while estado != 'halt' and pasos < 1000:
        # Manejo de cinta infinita
        if cabezal < 0: cinta.insert(0, 'B'); cabezal = 0
        if cabezal >= len(cinta): cinta.append('B')
            
        caracter = cinta[cabezal]
        clave = (estado, caracter)
        
        if clave in transiciones:
            nuevo_estado, escribir, direccion = transiciones[clave]
            cinta[cabezal] = escribir
            estado = nuevo_estado
            cabezal += 1 if direccion == 'R' else -1
        else:
            break # Detener si no hay transición definida
        pasos += 1
        
    return "".join(cinta).replace('B', '')

print(f"Complemento de '10110': {Problema_1('10110')}")
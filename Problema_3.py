def Problema_3(cadena_entrada):
    cinta = list(cadena_entrada)
    cabezal = 0
    estado = 'q0'
    
    transiciones = {
        # q0: Buscar un 0 para marcar con X
        ('q0', '0'): ('q1', 'X', 'R'),
        ('q0', 'Y'): ('q3', 'Y', 'R'), # Si encontramos Y al inicio, verificar si terminamos
        
        # q1: Avanzar a la derecha buscando el 1 correspondiente
        ('q1', '0'): ('q1', '0', 'R'),
        ('q1', 'Y'): ('q1', 'Y', 'R'),
        ('q1', '1'): ('q2', 'Y', 'L'), # Encontró el 1, lo marca con Y y regresa
        
        # q2: Regresar a la izquierda buscando la X
        ('q2', '0'): ('q2', '0', 'L'),
        ('q2', 'Y'): ('q2', 'Y', 'L'),
        ('q2', 'X'): ('q0', 'X', 'R'), # Encontró X, reinicia el ciclo
        
        # q3: Verificación final (asegurar que no queden caracteres sin emparejar)
        ('q3', 'Y'): ('q3', 'Y', 'R'),
        ('q3', 'B'): ('accept', 'B', 'L') # Éxito
    }
    
    pasos = 0
    while pasos < 2000:
        if estado == 'accept': return True
        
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
            break # Rechazo implícito
        pasos += 1
        
    return estado == 'accept'


print(f"¿Es '0011' válido?: {Problema_3('0011')}")
print(f"¿Es '001' válido?: {Problema_3('001')}")
def Problema_2(cadena_entrada):
    cinta = list(cadena_entrada)
    cabezal = 0
    estado = 'q0'
    
    transiciones = {
        # Fase 1: Ir al final de la derecha
        ('q0', '0'): ('q0', '0', 'R'),
        ('q0', '1'): ('q0', '1', 'R'),
        ('q0', 'B'): ('q1', 'B', 'L'), # Se Encontró el final, cambia a modo suma (q1)
        
        # Fase 2: Sumar 1 moviéndose a la izquierda
        ('q1', '0'): ('halt', '1', 'R'), # 0->1, no hay acarreo, fin.
        ('q1', '1'): ('q1', '0', 'L'),   # 1->0, llevamos acarreo a la izquierda.
        ('q1', 'B'): ('halt', '1', 'R')  
    }
    
    pasos = 0
    while estado != 'halt' and pasos < 1000:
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
            break
        pasos += 1
        
    return "".join(cinta).replace('B', '')


print(f"Sucesor de '1011': {Problema_2('1011')}")
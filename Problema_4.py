def Problema_4(cadena_entrada):
    cinta = list(cadena_entrada)
    cabezal = 0
    estado = 'q0'
    
    transiciones = {
        # q0: Ir al final de la parte "sin procesar"
        ('q0', '0'): ('q0', '0', 'R'),
        ('q0', '1'): ('q0', '1', 'R'),
        ('q0', 'X'): ('q_check', 'X', 'L'), # X/Y marcan bits ya procesados
        ('q0', 'Y'): ('q_check', 'Y', 'L'),
        ('q0', '#'): ('q_check', '#', 'L'), # Separador (si existiera)
        ('q0', 'B'): ('q_check', 'B', 'L'),

        # q_check: Mirar qué bit debemos mover
        ('q_check', '0'): ('q_carry0', 'X', 'R'), # Es un 0: márcalo X y llévalo
        ('q_check', '1'): ('q_carry1', 'Y', 'R'), # Es un 1: márcalo Y y llévalo
        ('q_check', 'X'): ('q_clean', 'X', 'R'),  # Solo quedan marcas: ir a limpiar
        ('q_check', 'Y'): ('q_clean', 'Y', 'R'),
        ('q_check', 'B'): ('q_clean', 'B', 'R'),  # Cinta vacía o fin

        # q_carry0: Llevar el 0 al final de la cinta
        ('q_carry0', 'X'): ('q_carry0', 'X', 'R'),
        ('q_carry0', 'Y'): ('q_carry0', 'Y', 'R'),
        ('q_carry0', '#'): ('q_write0', '#', 'R'),
        ('q_carry0', 'B'): ('q_write0', '#', 'R'), # Crea separador # virtualmente
        ('q_carry0', '0'): ('q_carry0', '0', 'R'),
        ('q_carry0', '1'): ('q_carry0', '1', 'R'),

        ('q_write0', '0'): ('q_write0', '0', 'R'),
        ('q_write0', '1'): ('q_write0', '1', 'R'),
        ('q_write0', 'B'): ('q_return', '0', 'L'), # Escribe el 0

        # q_carry1: Llevar el 1 al final de la cinta
        ('q_carry1', 'X'): ('q_carry1', 'X', 'R'),
        ('q_carry1', 'Y'): ('q_carry1', 'Y', 'R'),
        ('q_carry1', '#'): ('q_write1', '#', 'R'),
        ('q_carry1', 'B'): ('q_write1', '#', 'R'),
        ('q_carry1', '0'): ('q_carry1', '0', 'R'),
        ('q_carry1', '1'): ('q_carry1', '1', 'R'),

        ('q_write1', '0'): ('q_write1', '0', 'R'),
        ('q_write1', '1'): ('q_write1', '1', 'R'),
        ('q_write1', 'B'): ('q_return', '1', 'L'), # Escribe el 1

        # q_return: Volver al inicio absoluto para reiniciar el ciclo
        ('q_return', '0'): ('q_return', '0', 'L'),
        ('q_return', '1'): ('q_return', '1', 'L'),
        ('q_return', '#'): ('q_return', '#', 'L'),
        ('q_return', 'X'): ('q_return', 'X', 'L'),
        ('q_return', 'Y'): ('q_return', 'Y', 'L'),
        ('q_return', 'B'): ('q0', 'B', 'R'), 

        # q_clean: Borrar la basura (X, Y, #) de la izquierda
        ('q_clean', 'X'): ('q_clean', 'B', 'R'),
        ('q_clean', 'Y'): ('q_clean', 'B', 'R'),
        ('q_clean', '#'): ('q_clean', 'B', 'R'),
        ('q_clean', '0'): ('halt', '0', 'L'), # Encontró el resultado limpio
        ('q_clean', '1'): ('halt', '1', 'L'),
        ('q_clean', 'B'): ('halt', 'B', 'L')
    }

    pasos = 0
    while estado != 'halt' and pasos < 5000:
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

# Prueba
print(f"Reverso de '001': {Problema_4('001')}")


def copiar_lista(lista_original: list) -> list:
    nueva_lista = []
    
    for elemento in lista_original:
        nueva_lista.append(elemento)  
        
    return nueva_lista

alumnos = ["Luis", "Pablo", "Chavez", "Nass", ]
    
alumnos_copia = copiar_lista(alumnos)
    
print("Original:", alumnos)
print("Copia :", alumnos_copia)
    
print("\nMismo objeto en memoria?:", alumnos is alumnos_copia) 

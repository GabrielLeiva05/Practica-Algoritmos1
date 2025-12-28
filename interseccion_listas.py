from algo1 import * 
from linkedlist import *

def interseccion_listas(lista1, lista2):
    nodo_actual_lista1 = lista1.head
    nodo_intersector = None
    while nodo_actual_lista1 != None:
        nodo_actual_lista2 = lista2.head
        while nodo_actual_lista2 != None:
            if nodo_actual_lista1 == nodo_actual_lista2:
                nodo_intersector = nodo_actual_lista1
                return nodo_intersector.value
            nodo_actual_lista2 = nodo_actual_lista2.nextNode
        nodo_actual_lista1 = nodo_actual_lista1.nextNode
    
    return None

lista = LinkedList()

nodo1 = Node()
nodo2 = Node()
nodo3 = Node()
nodo4 = Node()

nodo1.value = 5
nodo2.value = 6
nodo3.value = 7
nodo4.value = 8
nodo1.nextNode = nodo2
nodo2.nextNode = nodo3
nodo3.nextNode = nodo4
nodo4.nextNode = None

lista.head = nodo1

lista2 = LinkedList()

nodo5 = Node()
nodo6 = Node()
nodo7 = Node()
nodo8 = Node()

nodo5.value = 1
nodo6.value = 2
nodo7.value = 3
nodo8.value = 4
nodo5.nextNode = nodo6
nodo6.nextNode = nodo7
nodo7.nextNode = nodo1
nodo8.nextNode = None

lista2.head = nodo5

print(interseccion_listas(lista, lista2))
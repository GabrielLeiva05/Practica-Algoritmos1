from algo1 import *
from linkedlist import *

def print_listas(lista):
    nodo_actual = lista.head
    while nodo_actual != None:
        print("[", nodo_actual.value, "]", end="")
        nodo_actual = nodo_actual.nextNode
    print("\n")

def copiar_lista(lista):
    lista_copiada = LinkedList()
    nodo_actual = lista.head
    
    while nodo_actual != None:
        add(lista_copiada, nodo_actual.value)
        nodo_actual = nodo_actual.nextNode
    return lista_copiada

def palindromo(lista_original):
    nodo_actual = lista_original.head
    copia = copiar_lista(lista_original)
    nodo_actual_reversa = copia.head
    es_palindromo = True
    while nodo_actual != None and nodo_actual_reversa != None:
        if nodo_actual.value != nodo_actual_reversa.value:
            es_palindromo = False
            return es_palindromo
        nodo_actual = nodo_actual.nextNode
        nodo_actual_reversa = nodo_actual_reversa.nextNode
    
    return es_palindromo

lista = LinkedList()

nodo1 = Node()
nodo2 = Node()
nodo3 = Node()
nodo4 = Node()

nodo1.value = 10
nodo2.value = 2
nodo3.value = 2
nodo4.value = 10
nodo1.nextNode = nodo2
nodo2.nextNode = nodo3
nodo3.nextNode = nodo4
nodo4.nextNode = None

lista.head = nodo1

print(palindromo(lista))
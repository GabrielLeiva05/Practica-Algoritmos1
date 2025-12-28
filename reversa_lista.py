from linkedlist import *

class LinkedList():
    head = None

class Node():
    value = None
    nextNode = None

def print_listas(L):
    currentNode = L.head
    while currentNode != None:
        print("[", currentNode.value ,"]",end="")
        currentNode = currentNode.nextNode
    print("\n")

def dar_vuelta_lista(lista):
    nodo_previo = None
    nodo_actual = lista.head
    nodo_siguiente = None
    
    if lista.head == None:
        return None
    
    while nodo_actual != None:
        nodo_siguiente = nodo_actual.nextNode
        nodo_actual.nextNode = nodo_previo
        nodo_previo = nodo_actual
        nodo_actual = nodo_siguiente
    
    lista.head = nodo_previo
    
    return None

lista = LinkedList()

nodo1 = Node()
nodo2 = Node()
nodo3 = Node()
nodo4 = Node()

nodo1.value = 10
nodo2.value = 2
nodo3.value = 3
nodo4.value = 4
nodo1.nextNode = nodo2
nodo2.nextNode = nodo3
nodo3.nextNode = nodo4
nodo4.nextNode = None

lista.head = nodo1

print_listas(lista)
dar_vuelta_lista(lista)
print_listas(lista)
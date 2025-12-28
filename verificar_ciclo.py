from array import *
from linkedlist import *
from random import * 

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

def verificar_ciclo(lista):
    puntero1 = lista.head
    puntero2 = lista.head
    
    if puntero1 == None:
        return None
    
    while puntero2 != None and puntero2.nextNode != None:
        puntero1 = puntero1.nextNode
        puntero2 = puntero2.nextNode.nextNode
        
        if puntero1 == puntero2:
            return True
    return None

lista_ciclica = LinkedList()

nodo1 = Node()
nodo2 = Node()
nodo3 = Node()
nodo4 = Node()

nodo1.value = 1
nodo2.value = 2
nodo3.value = 3
nodo4.value = 4
nodo1.nextNode = nodo2
nodo2.nextNode = nodo3
nodo3.nextNode = nodo4
nodo4.nextNode = nodo4

lista_ciclica.head = nodo1

print(verificar_ciclo(lista_ciclica))
from algo1 import *
from my_array import * 
from linkedlist import *
from random import *

def inicializar_array(array):
    longitud_array = len(array)
    for i in range(longitud_array):
        array[i] = randint(1, 10)
    return array

def print_listas(L):
    currentNode = L.head
    while currentNode != None:
        print("[", currentNode.value ,"]",end="")
        currentNode = currentNode.nextNode
    print("\n")

class LinkedList():
    head = None

class Node():
    value = None
    nextNode = None

def construir_linkedlist(array):
    lista_nueva = LinkedList()
    for i in range(len(array)-1, -1, -1):
        valor_para_nodo = array[i]
        add(lista_nueva, valor_para_nodo)
    return lista_nueva
array = inicializar_array(Array(4,0))
print(array)
print_listas(construir_linkedlist(array))
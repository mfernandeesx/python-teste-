# Importa deque, mas neste código não usamos. Pode ser removido sem problema
from collections import deque

# Função de ordenação rápida (Quick Sort)
def quick_sort(lista):
    # Caso base: se a lista tiver 0 ou 1 elemento, ela já está ordenada
    if len(lista) <= 1:
        return lista
    else:
        # Escolhe o primeiro elemento como pivô
        pivo = lista[0]

        # Cria uma lista com todos os elementos menores ou iguais ao pivô
        # Percorre todos os elementos exceto o pivô
        menores = [x for x in lista[1:] if x <= pivo]

        # Cria uma lista com todos os elementos maiores que o pivô
        maiores = [x for x in lista[1:] if x > pivo]

        # Chama recursivamente o quick_sort nos menores e maiores,
        # e junta o resultado com o pivô no meio
        return quick_sort(menores) + [pivo] + quick_sort(maiores)

# Lista de pedidos com valores desordenados
pedidos = [450, 1200, 300, 750, 600, 2000, 457]

# Mostra a lista ordenada usando Quick Sort
print("Pedidos ordenados (quick sort):", quick_sort(pedidos))



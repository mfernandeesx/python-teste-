# Importa a classe deque do Python
# deque é uma fila que permite adicionar e remover elementos rapidamente
# Vamos usar ela para a busca em largura (BFS)
from collections import deque

# Define uma classe chamada Node, que vai representar cada "pessoa" ou "nó" da árvore
class Node:
    def __init__(self, valor):
        # Cada nó guarda um valor, que aqui será o nome do personagem
        self.valor = valor
        # Cada nó também guarda uma lista de filhos (quem depende ou está conectado a ele)
        self.children = []

    # Função para adicionar filhos ao nó
    def add_child(self, *nodes):
        # extend permite adicionar vários nós de uma vez à lista de filhos
        self.children.extend(nodes)

# Função para imprimir a árvore de forma visual
def imprimir_arvore(no, nivel=0):
    # "indent" cria espaços antes do nome para mostrar a profundidade na árvore
    # Cada nível adiciona 4 espaços, para visualmente ficar parecido com uma árvore
    indent = " " * (4 * nivel)
    # Mostra o nome do nó atual com um traço na frente
    print(f"{indent}- {no.valor}")
    # Para cada filho do nó atual, chama a função novamente
    # Aumentando o nível, para o recuo ficar maior
    for child in no.children:
        imprimir_arvore(child, nivel + 1)

# Criação dos nós (personagens de Star Wars)
anakin = Node("Anakin Skywalker (Darth Vader)")
padme = Node("Padme Amidala")
shmi = Node("Shmi Skywalker")
obiwan = Node("Obi-Wan Kenobi")
luke = Node("Luke Skywalker")
leia = Node("Leia Organa")
han = Node("Han Solo")
ben = Node("Ben Solo (Kylo Ren)")
rey = Node("Rey")

# Conexão entre os nós (quem é "filho" de quem)
# anakin tem como filhos padme, shmi e obiwan
anakin.add_child(padme, shmi, obiwan)
# padme tem como filhos luke e leia
padme.add_child(luke, leia)
# leia tem como filhos han e ben
leia.add_child(han, ben)
# luke tem como filha rey
luke.add_child(rey)

# Função para buscar na árvore usando DFS (Depth-First Search / Busca em Profundidade)
# Pré-ordem significa que visitamos primeiro o nó atual, depois os filhos
def dfs_preorder(root):
    ordem = []  # Lista que vai guardar a ordem dos nós visitados
    def _dfs(node):
        if not node:
            return  # Se o nó não existir, para a função
        ordem.append(node.valor)  # Adiciona o valor do nó atual à lista
        for child in node.children:  # Para cada filho do nó
            _dfs(child)  # Chama a função recursivamente para visitar os filhos
    _dfs(root)  # Começa a busca a partir da raiz da árvore
    return ordem  # Retorna a lista com a ordem de visita

# Função para buscar na árvore usando BFS (Breadth-First Search / Busca em Largura)
# BFS visita todos os nós de um nível antes de passar para o próximo nível
def bfs(root):
    if not root:
        return []  # Se não houver raiz, retorna uma lista vazia
    # Criamos uma fila (deque) começando com o nó raiz
    # Também criamos uma lista para guardar a ordem dos nós visitados
    q, ordem = deque([root]), []
    # Enquanto a fila não estiver vazia
    while q:
        cur = q.popleft()  # Remove o primeiro nó da fila (quem está na frente)
        ordem.append(cur.valor)  # Adiciona o valor do nó à lista de ordem
        for child in cur.children:  # Para cada filho do nó atual
            q.append(child)  # Coloca o filho no final da fila
    return ordem  # Retorna a lista com a ordem de visita

# Bloco principal do programa, executa apenas se este arquivo for rodado diretamente
if __name__ == "__main__":
    print("Pré-ordem (DFS):")
    # Mostra a ordem dos nós visitados usando DFS
    print(" -> ".join(dfs_preorder(anakin)))

    print("\nLargura (BFS):")
    # Mostra a ordem dos nós visitados usando BFS
    print(" -> ".join(bfs(anakin)))






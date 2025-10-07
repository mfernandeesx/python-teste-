# Aqui estou trazendo (importando) uma "ferramenta" do Python chamada deque,
# que serve para criar filas (onde o primeiro que entra é o primeiro a sair).
from collections import deque

# Crio uma FILA vazia para guardar os clientes
fila = deque()

# Crio uma PILHA vazia para guardar as tarefas
# (a pilha funciona diferente da fila: o último que entra é o primeiro a sair).
pilha = []

# Peço o nome de 3 clientes e coloco cada um deles na FILA
for i in range(3):  # vai repetir 3 vezes
    nome = input(f'Nome do cliente {i+1}: ')
    fila.append(nome)  # adiciona o cliente no final da FILA

# Aviso que o atendimento vai começar
print("\nINICIANDO ATENDIMENTOS")

# Enquanto ainda houver clientes na FILA, vou atendendo um por um
while fila:
    cliente = fila.popleft()  # tiro o primeiro da FILA (quem chegou primeiro)
    print(f"Atendimento: {cliente}")  # mostro quem está sendo atendido

# Agora peço 3 tarefas e coloco cada uma delas na PILHA
for i in range(3):  # repete 3 vezes
    tarefa = input(f"Tarefa {i+1}: ")
    pilha.append(tarefa)  # adiciona a tarefa em cima da PILHA

# Aviso que as tarefas vão começar a ser executadas
print("\nEXECUTANDO TAREFAS:")

# Enquanto ainda houver tarefas na PILHA, vou executando uma por uma
while pilha:
    print(f"Executando: {pilha.pop()}")  
    # O pop() tira a última tarefa que entrou na PILHA,
    # ou seja, começo sempre pela mais recente.


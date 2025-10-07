# Exemplos de uso do print() para saída de dados
#print("hello world!")
#print("maycon")
#print("bem vindo ao aedp")
#print("nextage bb")
#print("minha idade é ", 21)
#print("meu salario é" + str(34000.56)) 

# Exemplo de entrada de dados com input()
#nome=input("qual o seu nome")
#print (nome)

# Operações matemáticas simples
#numero1=5
#PI = 3.14
#numero2=6
#print(numero1+numero2)

'''desafio 1 criar um programa para receber dois numeros e devolver a soma da tela'''
#num1=int(input("digite o numero 1:"))
#num2=int(input("digite o numero 2:"))
#print("o resultado e: " + str (num1+num2))
#print("fim do programa! bye bye :) ")

'''condicionais'''
# Exemplo de uso do if/else
# if False:
#     print("resposta verdadeiras")
# else:
#     print("resposta alternativa")

'''somar dois numeros e mostrar se  soma é maior 50 '''
# num1 = int(input("Digite o primeiro número: "))
# num2 = int(input("Digite o segundo número: "))
# soma = num1 + num2

# if soma > 50:
#     print(soma)
# else:
#     print("soma não pode ser apresentada")

'''laço de repetição'''
# Exemplo de while com else
# while False:
#     print("repetindo a verdade")
# else:
#     print("condição final")

'''tabuada
   número
multiplicador 
resultado
resultado = numero * multiplicador 
'''
# Exemplo de tabuada com while
# numero= int(input("qual é a tabuada?: "))
# multiplicador= 1 #contador 
# resultado= 0
# while multiplicador<=10 :
#     resultado=numero * multiplicador
#     print(f'{numero} x {multiplicador}={resultado}')
#     multiplicador= multiplicador +1

'''for tabuada'''
# Exemplo de tabuada com for
# numero= int(input("qual numero você quer:"))
# for multiplicador in range(1,10):
#     print(f'{numero} x{multiplicador}={numero * multiplicador}')

'''lista'''
# Exemplo de lista com diferentes tipos de dados
# lista=['adriano', 'maria', 45,True,34000.56]
# print(lista)
# print(lista[3])
# for indice,valor in enumerate(lista):
#     print(lista[indice])
#     lista[indice]='valor trocado'
   
# print(lista)

'''roteiro'''
# Exemplo de cálculo de média com entrada de dados e estrutura condicional
# nome = input("Qual é o seu nome? ")
# n = int(input("Quantos números você vai digitar? "))

# soma = 0
# for i in range(n):
#     valor = float(input(f"Digite o {i+1}° valor: "))
#     soma += valor

# media = soma / n

# if media >= 70:
#     status = "Excelente!"
# elif media >= 50:
#     status = "Bom."
# else:
#     status = "Precisa melhorar."

# print(f"\nOlá, {nome}!\nA média obtida foi {media:.2f}.\n{status}")

# Exemplo de pilha (estrutura LIFO)
pilha=[]
pilha.append("prato 1")  # Adiciona "prato 1" ao topo da pilha
pilha.append("prato 2")  # Adiciona "prato 2" ao topo da pilha
print(pilha.pop()) # Remove e exibe o último elemento adicionado ("prato 2")

# Exemplo de fila (estrutura FIFO) - contém erro proposital para estudo
fila= "deque"()  # Aqui deveria ser: from collections import deque; fila = deque()
fila.append("cliene 1")  # Adiciona "cliente 1" ao final da fila (erro de digitação em "cliene")
fila.append("cliente 2") # Adiciona "cliente 2" ao final da fila
print(fila.popleft())    # Remove e exibe o primeiro elemento da fila




















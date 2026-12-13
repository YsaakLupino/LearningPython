'''1. Escreva um programa em Python que: 
a)  Leia do usuário uma sequência de números inteiros separados por espaço e 
armazene-os em uma lista. 
b)  Realize as seguintes operações: 
i. Exiba a lista original. 
ii. Crie uma nova lista apenas com os números pares, mantendo a ordem original. 
iii. Crie outra lista com os elementos da lista original sem o primeiro e o último 
elemento (use fatiamento). 
iv. Calcule a média dos valores da lista original e exiba. 
v. Encontre o segundo maior valor da lista original.'''


#1
numeros = list(map(int, input("Digite uma sequencia de numeros separados por espaço: ").split()))

print("Lista original:", numeros)

pares = [n for n in numeros if n % 2 == 0]
print("Lista de pares:", pares)

sem_extremos = numeros[1:-1]
print("Lista sem o primeiro e último:", sem_extremos)

media = sum(numeros) / len(numeros) if numeros else 0
print("Média:", round(media, 2))


segundo_maior = sorted(set(numeros))[-2] if len(set(numeros)) >= 2 else None
print("Segundo maior valor:", segundo_maior)

'''2. Peça ao usuário para digitar uma lista de números inteiros separados por espaço e: 
a)  Converta-os para uma lista de inteiros. 
b)  Crie, usando list comprehension, uma nova lista contendo o quadrado de cada número 
da lista original. 
c) Exiba as duas listas. '''

numeros = list(map(int, input("Digite os números separados por espaço: ").split()))
quadrados = [n**2 for n in numeros]
print("Lista original:", numeros)
print("Quadrados:", quadrados)



'''3. Peça ao usuário para digitar uma frase qualquer e: 
a)  Separe as palavras da frase em uma lista. 
b)  Usando list comprehension, crie uma nova lista contendo apenas as palavras com mais 
de 4 letras. 
c) Exiba as duas listas.'''

frase = input("Digite uma frase: ")
palavras = frase.split()
palavras_filtradas = [p for p in palavras if len(p) > 4]

print("Lista original:", palavras)
print("Lista filtrada:", palavras_filtradas)

'''
4. Peça ao usuário para digitar um texto qualquer e: 
    a)  Separe todas as palavras do texto em uma lista (considere que as palavras são separadas 
por espaço). 
    b)  Converta essa lista em um set, para obter apenas as palavras únicas (eliminando 
repetições). 
    c) Exiba: 
'''

# 4. Palavras únicas
texto = input("Digite um texto: ")
palavras = texto.split()
palavras_unicas = set(palavras)

print("Palavras únicas:", palavras_unicas)
print("Quantidade:", len(palavras_unicas))
print("Em ordem:", sorted(palavras_unicas))


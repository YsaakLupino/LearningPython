
# LISTA 1



#1
numeros = [int(x) for x in input('Insira numeros separados por espaço').replace(' ','')]

print("Lista original:", numeros)

pares = [n for n in numeros if n % 2 == 0]
print("Lista de pares:", pares)

sem_extremos = numeros[1:-1]
print("Lista sem o primeiro e último:", sem_extremos)

media = sum(numeros) / len(numeros)
print("Média:", round(media, 2))

segundo_maior = sorted(numeros)[-2]
print("Segundo maior valor:", segundo_maior)


# 2

entrada = input("Digite números inteiros separados por espaço: ")
numeros = [int(x) for x in input('Insira numeros separados por espaço').replace(' ','')]

quadrados = [n**2 for n in numeros]

print("Lista original:", numeros)
print("Quadrados:", quadrados)


# 3)

frase = input("Digite uma frase: ")

palavras = frase.split()
filtradas = [p for p in palavras if len(p) > 4]

print("Lista original:", palavras)
print("Lista filtrada:", filtradas)




texto = input("Digite um texto: ")

palavras = texto.split()
palavras_unicas = set(palavras)

print("Palavras únicas:", palavras_unicas)
print("Quantidade:", len(palavras_unicas))
print("Em ordem:", sorted(palavras_unicas))


#Lista 2

# 1
def numeros_pares(lista):
    return [n for n in lista if n % 2 == 0]


# 2
def maior(a, b):
    return max(a, b)



# 3
def contar_vogais(texto):
    vogais = "aeiouAEIOU"
    return sum(1 for letra in texto if letra in vogais)


# 4
def concatenar(lista_strings):
    return ",".join(lista_strings)


# 5
def primos_ate_n(n):
    primos = []
    
    for num in range(2, n+1):
        primo = True
        
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                primo = False
                break
        
        if primo:
            primos.append(num)
    
    return primos


# 6
def pessoa_mais_velha(dicionario):
    return max(dicionario, key=dicionario.get)


# 7
def contar_ocorrencias(lista, x):
    return lista.count(x)


# 8
def quadrados(n):
    resultado = {}
    
    for i in range(1, n+1):
        resultado[i] = i**2
    
    return resultado


# 9
def palindromo(texto):
    texto = texto.lower().replace(" ", "")
    return texto == texto[::-1]


# 10
def segundo_maior(lista):
    lista_ordenada = sorted(lista)
    return lista_ordenada[-2]



array = [3,1,7,8,2,1,0,-1,-1.2,-1.23]

trocaTotal = 0
while True:
    troca = 0
    for idx, n in enumerate(array):
        
        
        ponteiroF = idx + 1
        
        if ponteiroF < len(array):

            if idx == 0:
                atual = n
            if atual > array[ponteiroF]:
                prox = array[ponteiroF]
                array[ponteiroF] = atual
                array[idx] = prox
                troca += 1
            if atual < array[ponteiroF]:
                atual = array[ponteiroF]
    if troca == 0:
        break
    trocaTotal += troca
    print(array)

print(trocaTotal)
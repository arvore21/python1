frutas = ["maçã", "banana", "uva"]
print(frutas)

#ver primeiro elemento da lista 
print(frutas[0])

#retornando demais elementos no seu index
print(frutas[1])
print(frutas[2])

#modificando
frutas[1] = "laranja"
print(frutas)

#adicionando itens
frutas.append("pêra")
print(frutas)

#adicionar no começo da lista 
frutas. insert(0, "abacaxi")
print(frutas)

#removendo itens
frutas.remove("uva")
print(frutas)

#tamanho da lista
numeros = [1, 2 ,4 ,3]
print(len(numeros))

#ordenando a lista 'SORT' em ordem crescente
numeros.sort()  
print(numeros)

#inverter - ordenda a lista em ordem decrescente
numeros.reverse()
print(numeros)

#verificar IN se existe: um valor específico na lista - em booleano
print(2 in numeros)

#adicionando vários elementos - Juntando listas
numeros = [10, 20, 30] + numeros
print(numeros)

#percorrer com FOR:laço/loop 
for n in numeros:
    print(n)


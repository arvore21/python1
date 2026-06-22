pessoa = {
    "nome": "Evorah",
    "idade": 43
}

print(pessoa)
print(pessoa["nome"])

#alterando valores
pessoa["idade"] = 31
print(pessoa)

#adicionando novo dado
pessoa["cidade"] = "São Paulo"
print(pessoa)

#removendo um dado de dicionário
del pessoa["idade"]
print(pessoa)

pessoaNova = {
    "primeironome": "Vania",
    "idade ": 50
}
 
#ver chaves
print(pessoaNova.keys())
 
#ver valores
print(pessoaNova.values())
 
#ver chave e valor
print(pessoaNova.items())
 
#verificar se chave existe
print("nome" in pessoaNova)
print("primeironome" in pessoaNova)
 
#usar get
print(pessoaNova.get("primeironome"))
 
#percorrer
for chave, valor in pessoaNova.items ():
    print(chave,".", valor)
    
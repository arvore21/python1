#Exercício 1 - Cálculo com resto e arredondamento

import math

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("Resto da divisão:", num1 % num2)
print("Primeiro número arredondado para cima:", math.ceil(num1))
print("Segundo número arredondado para baixo:", math.floor(num2))


#Exercício 2 - Cadastro simples com dicionário

cadastro = {}

cadastro["nome"] = input("Digite seu nome completo: ")
cadastro["salario"] = float(input("Digite seu salário: "))
cadastro["profissão"] = input("Digite sua profissão: ")

print("\nDados cadastrados:")
for chave, valor in cadastro.items():
    print(f"{chave}: {valor}")

if "salário" in cadastro:
    print("\nA chave 'salário' existe no dicionário.")

print("\nValores do dicionário:")
print(cadastro.values())


# Exercício 3 - Loop com contagem regressiva

for numero in range(10, 0, -1):
    if numero == 7:
        continue

    if numero == 3:
        break

    print(numero)


# Exercício 4 - Soma de lista com função

def somar_lista(lista):
    soma = 0

    for numero in lista:
        soma += numero

    return soma

valores = [10, 20, 30, 40]

resultado = somar_lista(valores)

print("Soma:", resultado)


# Exercício 5 - Entrada validada com While

senha_correta = "1234"

while True:
    senha = input("Digite a senha: ")

    if senha == senha_correta:
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta. Tente novamente.")


# Exercício 6 - Função com múltiplos tratamentos de erro


import math

def calcular_raiz(valor):
    try:
        numero = float(valor)

        if numero < 0:
            return "Erro: não existe raiz quadrada real de número negativo."
        
        return math.sqrt(numero)
    
    except ValueError:
        return "Erro: digite um número válido."
    
valor = input("Digite um número: ")

resultado = calcular_raiz(valor)

print(resultado)

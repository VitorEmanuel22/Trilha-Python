#Operadores aritéticos

hamburguer = 10
batata = 7

#-////ADIÇÃO////-
print(hamburguer+batata)

#-////SUBTRAÇÃO////-
print(hamburguer-batata)

#-////MULTIPLICAÇÃO////-
print(hamburguer*batata)

#-////DIVISÃO////-
print(hamburguer/batata)

#-////DIVISÃO INTEIRA////-
print(hamburguer//batata)

sorvete = 29

#-////MÓDULO////-
print(abs(sorvete))

#-////RESTO////-
print(hamburguer%batata)

#-////EXPONENCIAÇÃO////-
print(hamburguer**batata)

#Na matemática existe uma regra em que indica quais operações devem ser executadas primeiro. Isso é útil, pois ao analisar uma expressão, a depender da ordem das operações o valor pode ser diferente:

# x = 10 - 5 * 2
# Sem seguir a regra: 10
# Se seguir a regra: 0

print(hamburguer-batata*sorvete)
print((hamburguer-batata)*sorvete)
print(hamburguer**batata*sorvete)
print(hamburguer/batata*sorvete)

saldo = 450 
saque = 200

#igualdade
print(saldo == saque) #FALSE!!!

#não igual
print(saldo != saque) #TRUE!!!

#mais que
print(saldo > saque) #TRUE DNV!!!

#menor que
print(saldo < saque) #FALSE DNV!!!

#maior igual
print(saldo >= saque)

#menor igual
print(saldo <= saque)

#atribuição simples
pizza = 2
print(pizza)

#atribuição com adição
pizza += 2
print(pizza)

#atribuição com subtração
pizza -= 1
print(pizza)

#atribuição com multiplicação
pizza *= 3
print(pizza)

#atribuição com divisão
pizza /= 4
print(pizza)

#atribuição com divisão inteira
pizza //= 1
print(pizza)

#atribuição sabendo o resto
pizza %= 4
print(pizza)

#atribução com exponenciação
pizza **= 5
print(pizza)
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

# Operadores Lógicos são operadores utilizados em conjunto com os operadores de comparação para montar uma espressão lógica quando um operador de comparção é utilizado o resultado retornado é um boleando, dessa forma podemos combinar operadores de comparação com os operadores lógicos.

saldo = 1000
saque = 200
limite = 100

saldo >= saque #True!!! -> valor boleando
saque <= limite #False!!!

# Operador E (and)

saldo >= saque and saque <= limite
#Isso é False, já que o segundo fato e False, então tudo é False.

# Operador OU (or)

saldo >= saque or saque <= limite
#Isso é True, já que apenas um dos fatos tem que ser True para o conjunto ser True.

# Operador Negação (not)

contatos_emergencia = []
contatos_emergencia2 = ["Nicolas", "1199999"]

not 1000 > 1500
not contatos_emergencia
not "saque 1256;"
not ""

print("-////TABELA DA VERDADE////-")
print(True and True) #True!!
print(True or True) #True!!
print(True and False) #False!!
print(True or False) #True!!
print(False and False) #False!!
print(False or False) #False!!

# Operadores de Identidade são operadores utilizados para comparar se os dois objetos testados ocupam a mesma posição memória

bola = "tomas variável"
variavel = "tomas"
saldo, limite = 200, 200

variavel is bola #False!!
variavel is not bola #True!!
saldo is limite #True!!

# Operadores de Associação
# São operadores utilizados para verificar se um objeto está presente na sequência

curso = "Curso de Python"
frutas = ["laranja", "uva", "limão"]
saques = [1500,100]

"Python" in curso #False!! #Infelizmente essa merda era true
"maçã" not in frutas #True!!
"uva" in frutas #True!!
200 in saques #False!!
100 in saques #True!!
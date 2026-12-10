#W comentário
#Tipos de dados:
    #tipos q definem caracteristicas de um valor :D
    #permitem comportamentos especificos
    #cetos tipos demandam mais processamento do pc

#Seus Tipos
    #texto = correntes de caracteres
    #numeros = numeros wow (int, float)
    #sequencias = coleções ordenadas, q podem ser mutaveis, tuplas, imutaveis.
    #mapa = dicionarios q armazenam pares de chave e valo
    #coleção


#-////AULA////-

print(10+20)
print(68.5+0.5)
a = 20
b = 40
print(a+b)

#-///MODO INTERATIVO///-
# O interpretador Python pode executar em modo que possibilite o desenvolvedor a escrever código, e ver o resultado na hora

# Existem 2 duas formas de iniciar o modo interativo:
    #1 - chamando o interpretador (python)
    #2 - executando o script com a flag -i (python -i app.py)

    # dir - sem argumentos, retorna a lista de nomes do escopo local atual.
    # com argumentos, retorna a lista de atributos válidos para o objeto.

# help - invoca o sistema de ajuda integrado. É possível fazer buscas em modo interatível ou informar por parâmentro qual o nome do módulo, função, classe, método ou variável.

# Variaáveis: na Linguagem de programção, podem ser definidas como valores que podem sofrer alterações ao decorrer da execução do programa. Esses valores são variáveis, pois eles nascem com um valor e não necessáriamente devem permanecer com o mesmo durante a execução do programa.

idade = 15
name = "Vitor"
print(f'Meu nome é {name} e eu tenho {idade} anos.')

idade, name = (15, 'Vitor')
print(f'Meu nome é {name} e eu tenho {idade} anos.')

# Constantes: assim como nas variáveis, as constantes são utilizadas para armazenar valores. Uma constante nasce d eum valor e permanece com ele até o final da execução do programa, ou seja, o valor é imutável.

GASES_PERFEITOS = 0.082

# Boas Práticas!!
    #O padrão de nomes no Python é snake case deve escolher nomes sugestivos (ou seja, que lendo o nome da variável, sei o que ela significa).
    #Nome de constantes todo em maiúsculos.

#-////CAMEL CASE////-
primeiroNomePessoa = "Nicolas"

#-////PASCAL CASE////-
PrimeiraNomePessoa = "Nicolas"

#-////SNAKE CASE////-
primeiro_nome_pessoa = "Nicolas"

#-////SCREAMING SNAKE CASE////-
PRIMEIRO_NOME_PESSOA = "Nicolas"

#-////KEBAB CASE///-
# !! primeiro-nome-pessoa == "Nicolas"

#-////SCREAMING KEBAB CASE////-
# !! PRIMEIRO-NOME-PESSOA == "Nicolas"

# Em Python
    # snake_case para variáveis, funções e métodos
    # PascalCase para classes
    # SCREAMING_SNAKE_CASE  para constantes

preco = 10
preco_convertido = float(preco)
preco_dividido = preco/2
print(preco)
print(preco_convertido)
print(preco_dividido)

preco_inteiro = 5.8//2
print(preco_inteiro)
preco_interissimo = int(5.9)
print(preco_interissimo)

idade_nick = "14"
print(type(idade_nick))
idade_int = int(idade_nick)
print(type(idade_int))

# !!ERRO!! nome_convertido = float(primeiro_nome_pessoa)
# ValueError: could not convert string to float: 'Nicolas'

# Função input: a função built input  é utilizada quando queremos ler dados de entrada padrão (teclado). Ela recebe um argumento do tipo string, que é exibido para o usuário na saída (tela). A função lê a entrada, converte para string e retorna o valo.

a = float(input("Digite um número "))
b = float(input("Digite outro número "))
print(a + b)
print(type(a))

nome = input("Digite um nome: ") #já vem automaticamente em string! ^^

# Função print: a função buildin print é utilizada quando queremos exebir dados na saída (tela). Ela recebe um argumento obrigatório de tipo varargs de objetos e 4 argumentos opcionais (sep, end, file, flush). Todos os objetos são convertidos para string, separados por sep e terminados por end. A sting final é exebida para o usuário.

palavra1 = "Roberto"
palavra2 = "Barbosa"

print(palavra1, palavra2)
print(palavra1, palavra2, end = "...\n")
print(palavra1, palavra2, sep = "#")
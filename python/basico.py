# Este arquivo representa as anotações e oque eu compreendo do basico de PYTHON
# Primeiro as definições base
# variaveis não precisam de let ou const,elas apenas precisam do nome e do valor

variavel = "valor"

# a maioria do codigo ultilizado não usa ; {} [] para determinar o bloco e sim a identação de espaços
# alem disso usa mais : do que = como no javascript

if variavel == "valor":
    print("o valor da variavel tem o nome literal valor")

# as funções são identicas com pouquissima diferença

def checagem_de_valor(a) :
    print(f"o valor apresentado é do tipo: {type(a)}")
checagem_de_valor(variavel)

# existem lista dicionarios tuplas e conjuntos, primeiro as listas
# tem identação para serem acessadas (começa em 0 o primeiro valor) e usa[] alem de guardar todo
# tipo de valor incluindo duplicados

exemplo_lista = ["valor 1", 5 , True , 6.7]
print(exemplo_lista)

# Dicionarios usam {} e eles guardam valores em grupos de 2 onde vai ter= valor: valor relacionado 
# so da pra acessar seus valores escrevendo o primeiro valor da dupla

exemplo_dicionario = {
    "carro1":"mustang",
    "carro2":"ferrari",
    "tem carro?":True,
    True:False,
    variavel:"verdade"
}

print(exemplo_dicionario["tem carro?"])

# Tuplas usam () e são bem semelhantes as listas so que melhores pra pequenas quantidades de valores
# acessar os valores é semelhante as listas so que um pouco melhor
# Tuplas são imutaveis portanto não é possivel mudar o seu valor depois de atribui-lo

exemplo_tupla = ("valor1",2,3,True,False)

print(f"acessar o primeiro valor: {exemplo_tupla[0]}")
print(f"acessar de certo valor até outro(exemplo de ir do valor 0 até o 3):{exemplo_tupla[0:3]}")
print(f"acessar todos os valores{exemplo_tupla[::]}")

# Conjuntos são mais complicados mas são semelhantes aos dicionarios so que não guardam dupla de valores
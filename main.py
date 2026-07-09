import sys

toy = sys.argv[1]
mapa = []

with open(toy, "r") as arquivo:
    for linha in arquivo:
        linha_limpa = linha.strip()  # remove o \n do final
        mapa.append(linha_limpa)


print( "número de linhas do mapa:" , len(mapa), "quantidade de colunas no mapa:", len(mapa[0]))


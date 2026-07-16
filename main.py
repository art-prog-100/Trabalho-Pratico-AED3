import sys
from grafo import ListaAdjacencias, construir_grafo

def ler_mapa(toy):
    mapa = []
    with open(toy, "r") as arquivo:
     for linha in arquivo:
        linha_limpa = linha.strip()  # remove o \n do final
        mapa.append(linha_limpa)
    return mapa

def validar_mapa(mapa):
    total_I = 0
    total_T = 0
    total_F = 0


    for linha in mapa:
        if len(linha) != len(mapa[0]):
            print("erro mapa não retangular")
        
        
        #contando a quantidade de caracteres, I, T e F
        total_I = total_I + linha.count("I")
        total_T = total_T + linha.count("T")
        total_F = total_F + linha.count("F") 


    #requisitos solicitados para os caracteres I, T e F
    if total_I != 1:
        print("erro: deve haver exatamente uma posição inicial")
    if total_F != 1:
        print("erro: deve haver exatemente uma posição final")
    if total_T != 2:
        print("erro: deve haver exatamente doid portais")
    



def main():
    toy = sys.argv[1]
    mapa = ler_mapa(toy)
    validar_mapa(mapa)
    
    grafo = construir_grafo(mapa)
    grafo.printGrafo()
    
if __name__ == "__main__": 
    main()
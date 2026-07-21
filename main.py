import sys
from grafo import ListaAdjacencias, construir_grafo
from algoritmos import dijkstra, bellman_ford, floyd_warshall

def ler_mapa(toy):
    mapa = []
    with open(toy, "r") as arquivo:
     for linha in arquivo:
        linha_limpa = linha.strip()  # remove o \n do final
        mapa.append(linha_limpa)
    return mapa

def encontrar_posicoes(mapa):
    linhas = len(mapa)
    colunas = len(mapa[0])
    inicio = None
    fim = None
    for i in range(linhas):
        for j in range(colunas):
            if mapa[i][j] == 'I':
                inicio = i * colunas + j
            elif mapa[i][j] == 'F':
                fim = i * colunas + j
    return inicio, fim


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
    
def reconstruir_caminho(prev, s, f):
    caminho = []
    atual = f

    while atual != s:
        caminho.append(atual)
        atual = prev[atual]
    caminho.append(s)
    
    caminho.reverse()
    
    return caminho


def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <arquivo_mapa.txt>")
        return

    arquivo_mapa = sys.argv[1]
    mapa = ler_mapa(arquivo_mapa)
    
    # Constrói o grafo a partir do mapa lido
    grafo = construir_grafo(mapa)
    
    # Identifica o vértice inicial (I) e final (F)
    s, f = encontrar_posicoes(mapa)
    
    print("--- Testando Dijkstra ---")
    dist_dijkstra, prev_dijkstra = dijkstra(grafo, s)
    print(f"Custo para o destino (F): {dist_dijkstra[f]}")
    
    caminho = reconstruir_caminho(prev_dijkstra, s, f)
    print(caminho)
    
    print("\n--- Testando Bellman-Ford ---")
    dist_bf, prev_bf = bellman_ford(grafo, s)
    print(f"Custo para o destino (F): {dist_bf[f]}")
    
    print("\n--- Testando Floyd-Warshall ---")
    dist_fw, prev_fw = floyd_warshall(grafo)
    # No Floyd-Warshall, a distância entre a origem 's' e o destino 'f' é acessada por tupla (s, f)
    print(f"Custo para o destino (F): {dist_fw[(s, f)]}")
if __name__ == "__main__": 
    main()
import sys
import time
from grafo import ListaAdjacencias, construir_grafo
from algoritmos import dijkstra, bellman_ford, floyd_warshall
from concurrent.futures import ProcessPoolExecutor, TimeoutError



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

def reconstruir_caminho_fw(prev, s, f):
    # Se o destino for inacessível
    if prev.get((s, f)) is None:
        return [s]
        
    caminho = [f]
    atual = f
    
    while atual != s:
        # No Floyd-Warshall padrão da disciplina, prev[(i, j)] armazena o vértice 
        # que precede j no caminho vindo de i.
        atual = prev[(s, atual)]
        if atual is None:
            break
        caminho.append(atual)
        
    caminho.reverse()
    return caminho

def executar_e_medir(algoritmo, *args, limite=600.0):
    inicio = time.time()
    with ProcessPoolExecutor(max_workers=1) as executor:
        future = executor.submit(algoritmo, *args)
        try:
            dist, prev = future.result(timeout=limite)
        except TimeoutError:
            print("Tempo limite alcançado")
            executor.shutdown(wait=False, cancel_futures=True)
            return None, None, limite
    tempo_execucao = time.time() - inicio
    return dist, prev, tempo_execucao

def gerar_saida(mapa, caminho, colunas, nome_arquivo):
    # Transforma cada linha do mapa em uma lista de caracteres para permitir alterações
    mapa_modificado = [list(linha) for linha in mapa]
    
    # Percorre cada vértice/índice que faz parte do caminho mínimo encontrado
    for idx in caminho:
        # Converte o índice linear de volta para coordenadas (linha, coluna) da matriz
        i = idx // colunas
        j = idx % colunas
        
        caractere_atual = mapa_modificado[i][j]
        
        # O caractere só vira '*' se não for Início (I), Fim (F) ou Portal (T)
        if caractere_atual not in ['I', 'F', 'T']:
            mapa_modificado[i][j] = '*'
            
    # Escreve o resultado final em um novo arquivo de texto
    with open(nome_arquivo, 'w') as arquivo:
        for linha in mapa_modificado:
            arquivo.write("".join(linha) + "\n")



def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <arquivo_mapa.txt>")
        return

    arquivo_mapa = sys.argv[1]
    mapa = ler_mapa(arquivo_mapa) 
    validar_mapa(mapa)
    
    grafo = construir_grafo(mapa)
    s, f = encontrar_posicoes(mapa)
    colunas = len(mapa[0])
    
    print("--------------------------------------------------")
    print("Algoritmo de Dijkstra:")
    dist_dijkstra, prev_dijkstra, tempo_d = executar_e_medir(dijkstra, grafo, s)
    print(f"Custo: {dist_dijkstra[f]}")
    print(f"Tempo execução: {tempo_d:.4f} s")
    caminho_d = reconstruir_caminho(prev_dijkstra, s, f)
    gerar_saida(mapa, caminho_d, colunas, "saida_dijkstra.txt")
    print("--------------------------------------------------")
    print("Algoritmo de Bellman-Ford:")
    dist_bf, prev_bf, tempo_bf = executar_e_medir(bellman_ford, grafo, s)
    print(f"Custo: {dist_bf[f]}")
    print(f"Tempo execução: {tempo_bf:.4f} s")
    caminho_bf = reconstruir_caminho(prev_bf, s, f)
    gerar_saida(mapa, caminho_bf, colunas, "saida_bellman_ford.txt")
    
    print("--------------------------------------------------")
    print("Algoritmo de Floyd-Warshall:")
    dist_fw, prev_fw, tempo_fw = executar_e_medir(floyd_warshall, grafo)
    
    print(f"Custo: {dist_fw[(s, f)]}")
    print(f"Tempo execução: {tempo_fw:.4f} s")
    
    caminho_fw = reconstruir_caminho_fw(prev_fw, s, f)
    gerar_saida(mapa, caminho_fw, colunas, "saida_floyd_warshall.txt")
    print("Arquivo 'saida_floyd_warshall.txt' gerado com sucesso!")
    print("--------------------------------------------------")
  


if __name__ == "__main__": 
    main()
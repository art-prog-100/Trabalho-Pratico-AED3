def dijkstra(grafo, s):
    num_vertices = grafo.ordem()
    
    dist = {v: float('inf') for v in range(num_vertices)}
    prev = {v: None for v in range(num_vertices)}
    
    dist[s] = 0
    prev[s] = s

    vertices_abertos = set(range(num_vertices))
    vertices_fechados = set()

    while vertices_fechados != set(range(num_vertices)):
        u = min(vertices_abertos, key=lambda v: dist[v])

        vertices_fechados.add(u)
        vertices_abertos.remove(u)

        for v, peso in grafo.vizinhos(u):
            if v not in vertices_fechados and dist[v] > dist[u] + peso:
                dist[v] = dist[u] + peso
                prev[v] = u
                    
    return dist, prev

def bellman_ford(grafo, s):
    num_vertices = grafo.ordem()
    
    dist = {v: float('inf') for v in range(num_vertices)}
    prev = {v: None for v in range(num_vertices)}
    
    dist[s] = 0
    prev[s] = s

    for k in range(num_vertices):
        atualizou = False
        
        for u in range(num_vertices):
            for v, peso in grafo.vizinhos(u):
                if dist[v] > dist[u] + peso:
                    dist[v] = dist[u] + peso
                    prev[v] = u
                    atualizou = True
                    
        if not atualizou:
            break
            
    return dist, prev


def floyd_warshall(grafo):
    num_vertices = grafo.ordem()
    vertices = range(num_vertices)
    
    dist = {}
    prev = {}
    
    # 1. Inicialização
    for i in vertices:
        for j in vertices:
            if i == j:
                dist[(i, j)] = 0
                prev[(i, j)] = i
            elif grafo.possuiAresta(i, j):
                # Busca o peso da aresta diretamente no grafo
                # Como a lista guarda tuplas (v2, peso), precisamos encontrar o peso correspondente
                peso_arestas = dict(grafo.vizinhos(i))
                dist[(i, j)] = peso_arestas[j]
                prev[(i, j)] = i
            else:
                dist[(i, j)] = float('inf')
                prev[(i, j)] = None
                
    # 2. Processamento (Programação Dinâmica)
    for k in vertices:
        for i in vertices:
            for j in vertices:
                if dist[(i, j)] > dist[(i, k)] + dist[(k, j)]:
                    dist[(i, j)] = dist[(i, k)] + dist[(k, j)]
                    prev[(i, j)] = prev[(k, j)]
                    
    return dist, prev
# Representação computacional de um grafo por meio de lista de adjacências:
class ListaAdjacencias:
    # Inicializa o grafo:
    def __init__(self, numVertices):
      self.numVertices = numVertices
      self.numArestas = 0
      self.lista = [[] for i in range(numVertices)]

    # Retorna a ordem do grafo:
    def ordem(self):
      return self.numVertices

    # Retorna o tamanho do grafo:
    def tamanho(self):
      return self.numArestas

    # retorna a densidade do grafo:
    def densidade(self):
      return self.numArestas / (self.numVertices * (self.numVertices-1))

    # Adiciona uma aresta (v1, v2) no grafo:
    # peso é um parametro opcional
    def addAresta(self, v1, v2, peso = 1):
      self.lista[v1].append((v2, peso))
      self.numArestas += 1

    # retorna True se existe uma aresta (v1,v2) no grafo:
    def possuiAresta(self, v1, v2):
      for (idx, peso) in self.lista[v1]:
        if idx == v2:
          return True

      return False

    # retorna uma lista de tuplas (vertice, peso) com os vizinhos de v:
    def vizinhos(self, v):
      return self.lista[v]

    # retorna o grau (saida) de um vertice:
    def grau(self, v):
      return len(self.lista[v])

    # exibe o grafo no formato de matriz de adjacencias:
    def printGrafo(self):
      for i in range(self.numVertices):
        print(f"{i}: {self.lista[i]}")

    # retorna um subgrafo induzido pelo conjunto de vertices:
    def subgrafo(self, vertices):
      print("método subgrafo não implementado!")
      
      
#construir grafo
def construir_grafo(mapa):
    linhas = len(mapa)
    colunas = len(mapa[0])
    numVertices = linhas * colunas 
    grafo = ListaAdjacencias(numVertices)
    
    portais = []

    #loop só para localizar os portais
    for i in range(linhas):
        for j in range(colunas):
          if mapa[i][j] == "T":
            indice = i * colunas + j
            portais.append(indice)
            #adicionar indice à lista portais
      
    
    for i in range(linhas):
        for j in range(colunas):
            if mapa[i][j] == '#':
                continue
            
            v1 = i * colunas + j
            for (di,dj) in [(-1, 0),(1, 0),(0, -1),(0, 1)]:
                ni = i + di
                nj = j + dj
            
                if ni >= 0 and ni < linhas and nj >= 0 and nj < colunas and mapa[ni][nj] != '#':
                    v2 = ni * colunas + nj
                    
                    if v2 == portais[0]:
                      v2 = portais[1]
                    elif v2 == portais[1]:
                      v2 = portais[0]
                    custos = {"W":7,"S":4,"G":1,"T":0,"F":0,"I":0}
                    peso = custos[mapa[ni][nj]]
                    grafo.addAresta(v1,v2,peso)
            
    return grafo
            
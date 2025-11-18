import networkx as nx
import random
import time
import math

def gerar_pontos(qtd):
    pontos = []
    for _ in range(qtd):
        x = random.uniform(0, 100)
        y = random.uniform(0, 100)
        pontos.append((x, y))
    return pontos

def dist(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

def grafo_completo(pontos):
    G = nx.Graph()
    for i in range(len(pontos)):
        G.add_node(i, pos=pontos[i])

    for i in range(len(pontos)):
        for j in range(i+1, len(pontos)):
            G.add_edge(i, j, weight=dist(pontos[i], pontos[j]))
    return G

def grafo_near_planar(pontos, k=3):
    G = nx.Graph()
    for i in range(len(pontos)):
        G.add_node(i, pos=pontos[i])

    for i in range(len(pontos)):
        dists = []
        for j in range(len(pontos)):
            if i != j:
                dists.append((j, dist(pontos[i], pontos[j])))

        # order os mais pertona
        dists.sort(key=lambda x: x[1])

        # pegar só os k vizinhos
        for j, peso in dists[:k]:
            G.add_edge(i, j, weight=peso)
    return G

# rodar MST e medir tempo
def medir(G, algo):
    inicio = time.time()
    mst = nx.minimum_spanning_tree(G, algorithm=algo)
    fim = time.time()

    tempo = (fim - inicio) * 1000
    custo = 0
    for u, v, d in mst.edges(data=True):
        custo += d["weight"]
    return tempo, custo

if __name__ == "__main__":
    pontos = gerar_pontos(30)

    gc = grafo_completo(pontos)
    gn = grafo_near_planar(pontos)

    resultados = []

    for nome, g in [("Completo", gc), ("Near-Planar", gn)]:
        for alg in ["kruskal", "prim"]:
            t, c = medir(g, alg)
            resultados.append([nome, alg.capitalize(), round(t, 3), round(c, 2)])

    print("Resultados do experimento:\n")
    print("Tipo de Grafo | Algoritmo | Tempo (ms) | Custo Total")
    for r in resultados:
        print(r)

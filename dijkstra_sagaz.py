class GrafoListaAdjacencia:
    def __init__(self, dir=True):
        self.adj = {}
        self.dir = dir

    def inserir_vertice(self, v):
        if v not in self.adj:
            self.adj[v] = {}
            print(f"Vertice '{v}' inserido com sucesso")
        else:
            print(f"Vertice '{v}' ja existe")

    def remover_vertice(self, v):
        if v not in self.adj:
            print(f"Vertice '{v}' nao encontrado")
            return
        del self.adj[v]
        for vertice in self.adj:
            if v in self.adj[vertice]:
                del self.adj[vertice][v]
        print(f"Vertice '{v}' e suas arestas foram removidos")

    def inserir_aresta(self, u, v, peso=1):
        if u not in self.adj or v not in self.adj:
            print(f"Ambos os vertices ({u}, {v}) precisam existir")
            return
        self.adj[u][v] = peso
        print(f"Aresta ({u} --[{peso}]--> {v}) inserida")
        if not self.dir:
            self.adj[v][u] = peso

    def remover_aresta(self, u, v):
        if u in self.adj and v in self.adj[u]:
            del self.adj[u][v]
            print(f"Aresta ({u} --> {v}) removida")
            if not self.dir and u in self.adj[v]:
                del self.adj[v][u]
        else:
            print(f"Aresta ({u} --> {v}) nao existe")

    def exibir_graus(self):
        if not self.adj:
            print("O grafo esta vazio.")
            return
        print("\n--- Grau dos Vertices ---")
        for v in self.adj:
            grau_saida = len(self.adj[v])
            grau_entrada = sum(1 for u in self.adj if v in self.adj[u])
            if self.dir:
                print(f"Vertice '{v}': Saida = {grau_saida} | Entrada = {grau_entrada} | Total = {grau_saida + grau_entrada}")
            else:
                print(f"Vertice '{v}': Grau = {grau_saida}")

    def existe_aresta(self, u, v):
        existe = u in self.adj and v in self.adj[u]
        print(f"Existe aresta ({u} -> {v})? {'SIM' if existe else 'NAO'}")
        return existe

    def listar_vizinhos(self, v, silencioso=False):
        if v not in self.adj:
            if not silencioso:
                print(f"Vertice '{v}' nao encontrado.")
            return []
        vizinhos = list(self.adj[v].keys())
        if not silencioso:
            print(f"Vizinhos de '{v}' (Saida): {vizinhos}")
        return vizinhos

    def percurso_valido(self, sequencia_vertices):
        if not sequencia_vertices or len(sequencia_vertices) < 2:
            print("Percurso invalido: E necessario informar ao menos 2 vertices.")
            return False
        for i in range(len(sequencia_vertices) - 1):
            atual = sequencia_vertices[i]
            proximo = sequencia_vertices[i + 1]
            if atual not in self.adj or proximo not in self.adj[atual]:
                print(f"Percurso {' -> '.join(sequencia_vertices)}: INVALIDO (Falha na transicao {atual} -> {proximo})")
                return False
        print(f"Percurso {' -> '.join(sequencia_vertices)}: VALIDO")
        return True

    def exibir_grafo(self):
        print("\n--- Lista de Adjacencia ---")
        if not self.adj:
            print("(Grafo Vazio)")
        for vertice, vizinhos in self.adj.items():
            print(f"  {vertice} -> {vizinhos}")

    def busca_em_largura(self, origem):
        if origem not in self.adj:
            print(f"Vertice '{origem}' nao encontrado.")
            return []

        fila = [origem]
        visitados = [origem]
        ordem = []

        while fila:
            atual = fila.pop(0)
            ordem.append(atual)

            for vizinho in self.listar_vizinhos(atual, silencioso=True):
                if vizinho not in visitados:
                    visitados.append(vizinho)
                    fila.append(vizinho)

        print(f"Busca em largura: {' -> '.join(ordem)}")
        return ordem

    def menor_caminho(self, origem, destino):
        if origem not in self.adj or destino not in self.adj:
            print(f"Ambos os vertices ({origem}, {destino}) precisam existir.")
            return []

        fila = [origem]
        anterior = {origem: None}

        while fila:
            atual = fila.pop(0)

            if atual == destino:
                caminho = [destino]
                while atual != origem:
                    atual = anterior[atual]
                    caminho.append(atual)
                caminho.reverse()
                print(f"Menor caminho: {' -> '.join(caminho)}")
                print(f"Quantidade de arestas: {len(caminho) - 1}")
                return caminho

            for vizinho in self.listar_vizinhos(atual, silencioso=True):
                if vizinho not in anterior:
                    anterior[vizinho] = atual
                    fila.append(vizinho)

        print(f"Nao existe caminho entre '{origem}' e '{destino}'.")
        return []

    def busca_em_profundidade(self, origem):
        if origem not in self.adj:
            print(f"Vertice '{origem}' nao encontrado.")
            return []

        pilha = [origem]
        visitados = []

        while pilha:
            atual = pilha.pop()
            if atual not in visitados:
                visitados.append(atual)

            for vizinho in self.listar_vizinhos(atual, silencioso=True):
                if vizinho not in pilha and vizinho not in visitados:
                    pilha.append(vizinho)

        print(f"Busca em profundidade: {' -> '.join(visitados)}")
        return visitados

    def detectar_ciclo(self, origem):
        if origem not in self.adj:
            print(f"Vertice '{origem}' nao encontrado.")
            return False

        pilha = [{'vertice': origem, 'pai': None}]
        visitados = []

        while pilha:
            item = pilha.pop()
            atual = item['vertice']
            pai = item['pai']

            if atual not in visitados:
                visitados.append(atual)

            for vizinho in self.listar_vizinhos(atual, silencioso=True):
                na_pilha = any(elem['vertice'] == vizinho for elem in pilha)
                if not na_pilha and vizinho not in visitados:
                    pilha.append({'vertice': vizinho, 'pai': atual})
                else:
                    if vizinho != pai:
                        print(f"Ciclo detectado! (Transicao {atual} -> {vizinho})")
                        return True

        print("Nenhum ciclo detectado.")
        return False

    def dijkstra(self, origem, destino=None):
        if origem not in self.adj:
            print(f"Vertice '{origem}' nao encontrado.")
            return None
        if destino is not None and destino not in self.adj:
            print(f"Vertice '{destino}' nao encontrado.")
            return None

        distancias = {v: float('inf') for v in self.adj}
        anterior = {v: None for v in self.adj}
        distancias[origem] = 0
        nao_visitados = list(self.adj.keys())

        while nao_visitados:
            atual = min(nao_visitados, key=lambda v: distancias[v])
            if distancias[atual] == float('inf'):
                break

            nao_visitados.remove(atual)
            if destino is not None and atual == destino:
                break

            for vizinho, peso in self.adj[atual].items():
                if vizinho in nao_visitados:
                    nova_distancia = distancias[atual] + peso
                    if nova_distancia < distancias[vizinho]:
                        distancias[vizinho] = nova_distancia
                        anterior[vizinho] = atual

        if destino is not None:
            if distancias[destino] == float('inf'):
                print(f"Nao existe caminho entre '{origem}' e '{destino}'.")
                return [], float('inf')
            caminho = []
            curr = destino
            while curr is not None:
                caminho.append(curr)
                curr = anterior[curr]
            caminho.reverse()
            print(f"Menor caminho (Dijkstra): {' -> '.join(caminho)}")
            print(f"Custo total: {distancias[destino]}")
            return caminho, distancias[destino]

        print(f"\n--- Menores Caminhos a partir de '{origem}' (Dijkstra) ---")
        for v in self.adj:
            if distancias[v] == float('inf'):
                print(f"  {origem} -> {v}: Inacessivel")
            else:
                caminho = []
                curr = v
                while curr is not None:
                    caminho.append(curr)
                    curr = anterior[curr]
                caminho.reverse()
                print(f"  {origem} -> {v}: {' -> '.join(caminho)} (Custo: {distancias[v]})")
        return distancias, anterior


def menu():
    print("\n" + "="*40)
    print("      CONFIGURACAO INICIAL DO GRAFO")
    print("="*40)

    tipo = input("Deseja criar um grafo direcionado? (s/n): ").strip().lower()
    dir = tipo != 'n'
    g = GrafoListaAdjacencia(dir=dir)
    print("\nIniciando com Lista de Adjacencia...")

    while True:
        print("\n" + "="*40)
        print("            MENU DE OPCOES")
        print("="*40)
        print("1. Inserir vertice")
        print("2. Remover vertice")
        print("3. Inserir aresta")
        print("4. Remover aresta")
        print("5. Exibir grau de todos os vertices")
        print("6. Verificar se existe uma aresta")
        print("7. Listar vizinhos de um vertice")
        print("8. Verificar se um percurso e possivel")
        print("9. Exibir estrutura do grafo")
        print("10. Busca em largura (BFS)")
        print("11. Menor caminho (BFS)")
        print("12. Busca em profundidade (DFS)")
        print("13. Detectar ciclos (DFS)")
        print("14. Menor caminho ponderado (Dijkstra)")
        print("0. Sair")
        print("="*40)

        opcao = input("Escolha uma opcao (0-14): ").strip()

        if opcao == "1":
            v = input("Digite o nome do vertice: ").strip()
            if v:
                g.inserir_vertice(v)
        elif opcao == "2":
            v = input("Digite o nome do vertice a remover: ").strip()
            if v:
                g.remover_vertice(v)
        elif opcao == "3":
            u = input("Vertice de origem: ").strip()
            v = input("Vertice de destino: ").strip()
            peso_str = input("Peso da aresta (Enter para 1): ").strip()
            if u and v:
                if peso_str:
                    try:
                        peso = int(peso_str) if peso_str.isdigit() else float(peso_str)
                        g.inserir_aresta(u, v, peso)
                    except ValueError:
                        print("Peso invalido! Inserindo com peso padrao 1.")
                        g.inserir_aresta(u, v)
                else:
                    g.inserir_aresta(u, v)
        elif opcao == "4":
            u = input("Vertice de origem: ").strip()
            v = input("Vertice de destino: ").strip()
            if u and v:
                g.remover_aresta(u, v)
        elif opcao == "5":
            g.exibir_graus()
        elif opcao == "6":
            u = input("Vertice de origem: ").strip()
            v = input("Vertice de destino: ").strip()
            if u and v:
                g.existe_aresta(u, v)
        elif opcao == "7":
            v = input("Digite o nome do vertice: ").strip()
            if v:
                g.listar_vizinhos(v)
        elif opcao == "8":
            entrada = input("Digite a sequencia de vertices separada por espaco (ex: A B C D): ").strip()
            if entrada:
                percurso = entrada.split()
                g.percurso_valido(percurso)
        elif opcao == "9":
            g.exibir_grafo()
        elif opcao == "10":
            origem = input("Vertice de origem: ").strip()
            if origem:
                g.busca_em_largura(origem)
        elif opcao == "11":
            origem = input("Vertice de origem: ").strip()
            destino = input("Vertice de destino: ").strip()
            if origem and destino:
                g.menor_caminho(origem, destino)
        elif opcao == "12":
            origem = input("Vertice de origem: ").strip()
            if origem:
                g.busca_em_profundidade(origem)
        elif opcao == "13":
            origem = input("Vertice de origem: ").strip()
            if origem:
                g.detectar_ciclo(origem)
        elif opcao == "14":
            origem = input("Vertice de origem: ").strip()
            destino = input("Vertice de destino (Enter para todos): ").strip()
            if origem:
                g.dijkstra(origem, destino if destino else None)
        elif opcao == "0":
            print("\nSaindo do programa. Ate logo!")
            break
        else:
            print("Opcao invalida! Tente novamente.")


if __name__ == "__main__":
    menu()
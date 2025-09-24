class Graph:
    def __init__(self, size):
        self.adj_matrix = [[0] * size for _ in range(size)]
        self.size = size
        self.vertex_data = [''] * size

    def add_edge(self, u, v, weight):
        if 0 <= u < self.size and 0 <= v < self.size:
            self.adj_matrix[u][v] = weight
            # Si quieres grafo dirigido, comenta la siguiente línea
            self.adj_matrix[v][u] = weight  

    def add_vertex_data(self, vertex, data):
        if 0 <= vertex < self.size:
            self.vertex_data[vertex] = data

    def dijkstra(self, start_vertex_data):
        start_vertex = self.vertex_data.index(start_vertex_data)
        distances = [float('inf')] * self.size
        distances[start_vertex] = 0
        visited = [False] * self.size
        previous = [None] * self.size  # Para reconstruir el camino

        for _ in range(self.size):
            min_distance = float('inf')
            u = None
            for i in range(self.size):
                if not visited[i] and distances[i] < min_distance:
                    min_distance = distances[i]
                    u = i
            
            if u is None:
                break
            
            visited[u] = True

            for v in range(self.size):
                if self.adj_matrix[u][v] != 0 and not visited[v]:
                    alt = distances[u] + self.adj_matrix[u][v]
                    if alt < distances[v]:
                        distances[v] = alt
                        previous[v] = u  # Guardar el nodo anterior

        return distances, previous

    def shortest_path(self, start, end):
        distances, previous = self.dijkstra(start)
        path = []
        current = self.vertex_data.index(end)
        while current is not None:
            path.insert(0, self.vertex_data[current])
            current = previous[current]
        return path, distances[self.vertex_data.index(end)]


# ====== Uso del grafo ======

# Crear el grafo con 6 nodos
g = Graph(6)

# Nombres de los nodos
g.add_vertex_data(0, 'A')  # Fábrica
g.add_vertex_data(1, 'B')  # Transporte
g.add_vertex_data(2, 'C')  # Almacén
g.add_vertex_data(3, 'D')  # Tienda
g.add_vertex_data(4, 'E')  # Cliente final
g.add_vertex_data(5, 'F')  # Logística inversa

# Conexiones con pesos (ejemplo: costos, tiempo, distancia)
g.add_edge(0, 1, 2)  # A → B
g.add_edge(1, 2, 3)  # B → C
g.add_edge(2, 3, 1)  # C → D
g.add_edge(2, 4, 4)  # C → E
g.add_edge(3, 4, 2)  # D → E
g.add_edge(4, 5, 3)  # E → F
g.add_edge(5, 2, 2)  # F → C
g.add_edge(3, 5, 4)  # D → F
g.add_edge(5, 0, 5)  # F → A

# Ejemplo 1: de A (Fábrica) a E (Cliente)
path, dist = g.shortest_path('A', 'E')
print(f"Ruta más corta de A a E: {' -> '.join(path)} (costo {dist})")

# Ejemplo 2: de D (Tienda) a A (Fábrica)
path, dist = g.shortest_path('D', 'A')
print(f"Ruta más corta de D a A: {' -> '.join(path)} (costo {dist})")

# Ejemplo 3: de E (Cliente) a C (Almacén)
path, dist = g.shortest_path('E', 'C')
print(f"Ruta más corta de E a C: {' -> '.join(path)} (costo {dist})")

# Ejemplo 4: de F (Logística inversa) a E (Cliente)
path, dist = g.shortest_path('F', 'E')
print(f"Ruta más corta de F a E: {' -> '.join(path)} (costo {dist})")

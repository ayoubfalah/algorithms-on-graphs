class GraphUtils:
    """Helpers for working with graphs."""

    @staticmethod
    def build_adjacency_list(raw, *, undirected=True):
        """
        Build the adjacency list of a graph.

        :param raw: "n m", then m edges "u v", with vertices numbered from 0
        :param undirected: if False, add each edge only in one direction
        :return: a list where adj[u] contains the neighbors of u
        """
        data = list(map(int, raw.split()))
        n, m = data[:2]

        adj = [[] for _ in range(n)]
        for i in range(2, 2*m + 2, 2):
            u = data[i]
            v = data[i+1]
            adj[u].append(v)
            if undirected:
                adj[v].append(u)

        return adj

    @staticmethod
    def edge_set(raw):
        """
        Build the set of directed edges of a graph.

        :param raw: edges u v
        :return: a set of tuples u v
        """
        data = list(map(int, raw.split()))
        edges = set()
        for i in range(0, len(data), 2):
            edges.add((data[i], data[i+1]))

        return edges
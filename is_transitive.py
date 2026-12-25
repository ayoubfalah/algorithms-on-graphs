import sys

from graph_utils import GraphUtils

def is_transitive_naive(relation):
    """
    Verify whether a relation is transitive.

    Runs in O(m^2), where m is the number of edges.

    :param relation: a set of tuples (u, v)
    :return: True if the relation is transitive, False otherwise
    """
    for (a, b) in relation:
        for (c, d) in relation:
            if b == c and (a, d) not in relation:
                return False
    return True

def is_transitive(adj):
    """
    Verify whether a directed graph is transitive.

    Runs in O(n^2 * m), where n is the number of vertices and m the
    number of edges.

    :param adj: a list where adj[u] contains the out-neighbors of u
    :return: True if the graph is transitive, False otherwise
    """
    for a in range(len(adj)):
        for b in adj[a]:
            for d in adj[b]:
                if d not in adj[a]:
                    return False
    return True


def is_transitive_faster(adj):
    """
    Verify whether a directed graph is transitive.

    Runs in O(n * m), where n is the number of vertices and m the
    number of edges.

    :param adj: a list where adj[u] contains the out-neighbors of u
    :return: True if the graph is transitive, False otherwise
    """
    n = len(adj)
    characteristic_vector = [-1] * n
    for a in range(n):
        for d in adj[a]:
            characteristic_vector[d] = a
        for b in adj[a]:
            for d in adj[b]:
                if characteristic_vector[d] != a:
                    return False
    return True

if __name__ == "__main__":
    edges_set = GraphUtils.edge_set(sys.stdin.read())
    print(is_transitive_naive(edges_set))

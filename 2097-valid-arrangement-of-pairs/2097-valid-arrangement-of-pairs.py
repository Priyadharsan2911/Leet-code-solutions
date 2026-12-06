from collections import defaultdict


class Solution:

  def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
    graph = defaultdict(list)
    out_deg = defaultdict(int)
    in_deg = defaultdict(int)

    for u, v in pairs:
      graph[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1

    # In a directed Eulerian path, the start node (if not a circuit)
    # has out_degree - in_degree == 1. Otherwise, any node with
    # outgoing edges can start an Eulerian circuit.
    start = pairs[0][0]
    for node in out_deg:
      if out_deg[node] - in_deg[node] == 1:
        start = node
        break

    path_nodes = []
    stack = [start]

    while stack:
      curr = stack[-1]
      if graph[curr]:
        nxt = graph[curr].pop()
        stack.append(nxt)
      else:
        path_nodes.append(stack.pop())

    path_nodes.reverse()
    return [
        [path_nodes[i], path_nodes[i + 1]] for i in range(len(path_nodes) - 1)
    ]
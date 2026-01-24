from collections import deque

class Graph:
    def __init__(self):
        self.adj_list = {}
        
    def add_vertex(self, v):
        if v not in self.adj_list:
            self.adj_list[v] = []
            
    def add_edge(self, v, u):
        if v not in self.adj_list:
            self.add_vertex(v)
        if u not in self.adj_list:
            self.add_vertex(u)
            
        self.adj_list[v].append(u)
        self.adj_list[u].append(v)
    
    def dfs_recursive(self, v, visited=None, res=None):
        if v not in self.adj_list:
            return
        
        if visited is None:
            visited = set()
        
        if res is None:
            res = []
        
        visited.add(v)
        res.append(v)
        
        for neighbour in self.adj_list[v]:
            if neighbour not in visited:
                self.dfs_recursive(neighbour, visited, res)
        
        return res
    
    def dfs_iterative(self, v):
        if v not in self.adj_list:
            return []
        
        visited = {v}
        stack = [v]
        res = []
        
        while stack:
            popped = stack.pop()
            res.append(popped)
                
            for neighbor in self.adj_list[popped]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
                        
        return res
    
    def bfs(self, v):
        if v not in self.adj_list:
            return []
        
        visited = {v}  
        queue = deque([v])
        res = []
        
        while queue:
            popped = queue.popleft()
            res.append(popped)
                
            for neighbour in self.adj_list[popped]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
                        
        return res
        
   
    def print_graph(self):
        for v in self.adj_list:
            print(f"{v}: {self.adj_list[v]}")
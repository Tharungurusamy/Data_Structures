class Graph:                                         
    def __init__(self):                              
        self.adj_list = {}                           
    def addVertex(self, vertex):                     
        if vertex not in self.adj_list:              
            self.adj_list[vertex] = []               
    def addEdge(self, u, v):                         
        if u not in self.adj_list:                   
            self.addVertex(u)                        
        if v not in self.adj_list:                   
            self.addVertex(v)                        
        self.adj_list[u].append(v)                   
        self.adj_list[v].append(u)                   
    def display(self):                               
        for vertex in self.adj_list:                 
            print(vertex, ":", self.adj_list[vertex])
g = Graph()                                          
g.addVertex(1)                                       
g.addVertex(2)                                       
g.addEdge(1, 2)                                      
g.addEdge(1, 3)                                      
g.display()                                           
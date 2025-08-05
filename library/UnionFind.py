from collections import defaultdict

class UnionFind:
    def __init__(self, n):
        self.n = n
        self.parent = [-1]*n

    def find(self, x):
        if self.parent[x] < 0:
            return x
        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        x_root = self.find(x)
        y_root = self.find(y)

        if x_root == y_root:
            return
        
        if self.parent[x_root] > self.parent[y_root]:
            x_root, y_root = y_root, x_root
        
        self.parent[x_root] += self.parent[y_root]
        self.parent[y_root] = x_root
    
    def size(self, x):
        return -self.parent[self.find(x)]
    
    def same(self, x, y):
        return self.find(x) == self.find(y)
    
    def members(self, x):
        root = self.find(x)
        res = []
        for i in range(self.n):
            if (self.find(i) == root):
                res.append(i)
        return res
    
    def roots(self):
        res = []
        for i in range(self.n):
            if (self.parent[i] < 0):
                res.append(i)
        return res
    
    def group_count(self):
        return len(self.roots())
    
    def all_group_members(self):
        group_members = defaultdict(list)
        for i in range(self.n):
            group_members[self.find(i)].append(i)
        return group_members
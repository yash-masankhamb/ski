import heapq
graph = {
    'a': [('b', 1)],
    'b': [('a', 1), ('c', 1), ('d', 3)],
    'c': [('b', 1), ('e', 1)],
    'd': [('b', 3), ('e', 1), ('h', 1)],
    'e': [('c', 1), ('d', 1), ('f', 1), ('g', 2)],
    'f': [('e', 1), ('g', 1)],
    'g': [('e', 2), ('f', 1), ('h', 1)],
    'h': [('d', 1), ('g', 1)]
}

heu = {
    'a':4,
    'b':3,
    'c':2,
    'd':2,
    'e':1,
    'f':0,
    'g':1,
    'h':2
}

def ucs(start,goal):
    pq=[(0,start,[start])]
    visited=set()

    while pq:
        cost,c,path=heapq.heappop(pq)
        if c==goal:
            return cost,path
        
        if c not in visited:
            visited.add(c)

            for neigh,dist in graph[c]:
                if neigh not in visited:
                    new_cost=cost+dist
                    heapq.heappush(pq,(new_cost,neigh,path+[neigh]))
    return 0,None

def astar(start,goal):
    pq=[(heu[start],0,start,[start])]
    visited=set()

    while pq:
        f,cost,c,path=heapq.heappop(pq)
        if c==goal:
            return cost,path
        
        if c not in visited:
            visited.add(c)

            for neigh,dist in graph[c]:
                if neigh not in visited:
                    
                    new_cost=cost+dist
                    new_f=new_cost+heu[neigh]
                    heapq.heappush(pq,(new_f,new_cost,neigh,path+[neigh]))
    return 0,None


def main():
    while True:
        print('Enter 1 for ucs and 2 for a* and 3 for exit')
        ch=int(input("Enter ur ch"))

        if ch==1:
            start=input("Enter start : ")
            goal=input("Enter goal : ")
            cost,path=ucs(start,goal)
            print("Ucs path : ","->".join(path))
            print(cost)
        
        elif ch==2:
            start=input("Enter start : ")
            goal=input("Enter goal : ")
            cost,path=astar(start,goal)
            print("A* path : ","->".join(path))
            print(cost)
            
        
        elif ch==3:
            break
            




if __name__=="__main__":
    main()



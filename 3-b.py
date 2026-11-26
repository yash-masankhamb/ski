def create_graph():
 
    adj = {
    "Maharashtra": ["Gujarat", "Madhya Pradesh", "Goa"],
    "Gujarat": ["Maharashtra", "Madhya Pradesh"],
    "Madhya Pradesh": ["Maharashtra", "Gujarat"],
    "Goa": ["Maharashtra"]
    }
    #M->1
    #MP->2
    #Guj->3
    #Goa->4
 
    return adj

def create_colors():
    colors=input("Enter the colors : ").split() #red green blue
    return colors

#2nd function
def issafe(node,color,adj,assigned):
    #check all the neighbours if same color return false 
    for neigh in adj[node]:
        if neigh in assigned and assigned[neigh]==color:
            return False
    return True


#1st functions using dfs and backtracking 
def solve_graph_coloring(adj,colors,assigned):
    #all nodes can be colored
    if len(adj)==len(assigned):
        return True 
    for node in adj:
        if node not in assigned:
            for color in colors:
                if issafe(node,color,adj,assigned):
                    assigned[node]=color
                    if solve_graph_coloring(adj,colors,assigned):
                        return True
                    del assigned[node]
            return False
    return False

        
    
#3rd function to check if the solution is valid or not
def valid_solution(adj,assigned):
    for node in adj:
        for neigh in adj[node]:
            if neigh in assigned and assigned[neigh]==assigned[node]:
                return False
    return True

def display_coloring(assigned):
    print("----Graph Coloring----")
    for node,color in assigned.items():
        print(node,"-",color)

def main():
    adj=create_graph()
    colors=create_colors()
    assigned={}

    print("available colors : ",colors)

    if solve_graph_coloring(adj,colors,assigned):
        if valid_solution(adj,assigned):
            print('Valid coloring')
            display_coloring(assigned)

        else:
            print('Invalid coloring')
    else:
        print('Graph coloring cannot be done')

    

#main guard
if __name__=="__main__":
    main()

import heapq

# ---------------------------------------
# 1. Create graph with distances
# ---------------------------------------

graph = {
    'Pune': {'Mumbai': 150, 'Nashik': 210, 'Surat': 280},

    'Mumbai': {'Pune': 150, 'Nashik': 170, 'Vadodara': 350},

    'Nashik': {'Pune': 210, 'Mumbai': 170,
               'Indore': 410, 'Surat': 230},

    'Surat': {'Pune': 280, 'Nashik': 230,
              'Vadodara': 150, 'Ahmedabad': 270},

    'Vadodara': {'Mumbai': 350, 'Surat': 150,
                 'Ahmedabad': 110, 'Jaipur': 650},

    'Ahmedabad': {'Surat': 270, 'Vadodara': 110,
                  'Jaipur': 660, 'Delhi': 930},

    'Indore': {'Nashik': 410, 'Bhopal': 195,
               'Jaipur': 590},

    'Bhopal': {'Indore': 195, 'Jaipur': 600},

    'Jaipur': {'Vadodara': 650, 'Indore': 590,
               'Bhopal': 600, 'Ahmedabad': 660,
               'Delhi': 280},

    'Delhi': {'Jaipur': 280, 'Ahmedabad': 930}
}


# ---------------------------------------
# 2. Heuristic values for A*
# ---------------------------------------

heuristic = {
    'Pune': 1170,
    'Mumbai': 1150,
    'Nashik': 970,
    'Surat': 940,
    'Ahmedabad': 775,
    'Vadodara': 800,
    'Indore': 670,
    'Bhopal': 600,
    'Jaipur': 235,
    'Delhi': 0
}


# ---------------------------------------
# 3. Uniform Cost Search (Uninformed)
# ---------------------------------------

def uniform_cost_search(start, goal):

    # Priority queue stores cost, city and path
    queue = [(0, start, [start])]

    visited = set()
    nodes_visited = 0

    while queue:

        cost, city, path = heapq.heappop(queue)

        if city in visited:
            continue

        visited.add(city)
        nodes_visited += 1

        # Check if destination is reached
        if city == goal:
            return path, cost, nodes_visited

        # Explore neighbouring cities
        for neighbour, distance in graph[city].items():

            if neighbour not in visited:

                new_cost = cost + distance
                new_path = path + [neighbour]

                heapq.heappush(
                    queue,
                    (new_cost, neighbour, new_path)
                )

    return None, float('inf'), nodes_visited


# ---------------------------------------
# 4. A* Search (Informed)
# ---------------------------------------

def a_star_search(start, goal):

    # Priority queue stores f(n), g(n), city and path
    queue = [(heuristic[start], 0, start, [start])]

    visited = set()
    nodes_visited = 0

    while queue:

        f, cost, city, path = heapq.heappop(queue)

        if city in visited:
            continue

        visited.add(city)
        nodes_visited += 1

        # Check if destination is reached
        if city == goal:
            return path, cost, nodes_visited

        # Explore neighbours
        for neighbour, distance in graph[city].items():

            if neighbour not in visited:

                new_cost = cost + distance

                # Calculate f(n) = g(n) + h(n)
                new_f = new_cost + heuristic[neighbour]

                new_path = path + [neighbour]

                heapq.heappush(
                    queue,
                    (new_f, new_cost, neighbour, new_path)
                )

    return None, float('inf'), nodes_visited


# ---------------------------------------
# 5. Take input from user
# ---------------------------------------

print("SHORTEST PATH FINDER")
print("--------------------")

start = input("Enter starting city: ").title()
goal = input("Enter destination city: ").title()

if start not in graph or goal not in graph:
    print("Invalid city name!")

else:

    # Run both algorithms
    path1, cost1, visited1 = uniform_cost_search(start, goal)

    path2, cost2, visited2 = a_star_search(start, goal)

    # -----------------------------------
    # 6. Display UCS result
    # -----------------------------------

    print("\nUNIFORM COST SEARCH")
    print("-------------------")

    print("Path:", " -> ".join(path1))
    print("Total Distance:", cost1, "km")
    print("Nodes Visited:", visited1)

    # -----------------------------------
    # 7. Display A* result
    # -----------------------------------

    print("\nA STAR SEARCH")
    print("-------------")

    print("Path:", " -> ".join(path2))
    print("Total Distance:", cost2, "km")
    print("Nodes Visited:", visited2)

    # -----------------------------------
    # 8. Compare results
    # -----------------------------------

    print("\nPERFORMANCE COMPARISON")
    print("----------------------")

    print("UCS Distance:", cost1, "km")
    print("A* Distance:", cost2, "km")

    if cost1 == cost2:
        print("Both algorithms found the same minimum distance.")

    else:
        print("The algorithms found different distances.")

    print("\nUCS Nodes Visited:", visited1)
    print("A* Nodes Visited:", visited2)

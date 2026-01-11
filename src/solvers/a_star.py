import heapq
import time

class AStarSolver:
    def __init__(self):
        pass

    def heuristic(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def solve(self, problem):
        start_time = time.time()
        start = problem.start
        goal = problem.goal

        open_set = []
        heapq.heappush(open_set, (self.heuristic(start, goal), 0, start))
        
        came_from = {}
        g_score = {start: 0}
        
        closed_set = set()
        
        nodes_expanded = 0
        tie_breaker = 0
        
        while len(open_set) > 0:
            current_f, _, current = heapq.heappop(open_set)
            
            if current in closed_set:
                continue
            
            if current == goal:
                end_time = time.time()
                return {
                    'path': self.reconstruct_path(came_from, current),
                    'nodes_expanded': nodes_expanded,
                    'time': end_time - start_time,
                    'max_memory': len(g_score)
                }
            
            closed_set.add(current)
            nodes_expanded += 1
            
            neighbors = problem.get_neighbors(current)
            for neighbor in neighbors:
                if neighbor in closed_set:
                    continue

                tentative_g = g_score[current] + 1
                
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f = tentative_g + self.heuristic(neighbor, goal)
                    
                    tie_breaker += 1
                    heapq.heappush(open_set, (f, tie_breaker, neighbor))
                        
        end_time = time.time()
        return {
            'path': None,
            'nodes_expanded': nodes_expanded,
            'time': end_time - start_time,
            'max_memory': len(g_score)
        }

    def reconstruct_path(self, came_from, current):
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        return path[::-1]

if __name__ == "__main__":
    import sys
    import os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
    from src.problem import GridProblem

    p = GridProblem(10, seed=42)
    s = AStarSolver()
    res = s.solve(p)
    print("Time:", res['time'])
    print("Path:", res['path'])

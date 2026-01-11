from pysat.solvers import Glucose3
import time

class SATSolver:
    def __init__(self, max_horizon_factor=2):
        self.max_horizon_factor = max_horizon_factor

    def solve(self, problem):
        start_time = time.time()
        start = problem.start
        goal = problem.goal
        size = problem.size
        
        min_k = abs(start[0] - goal[0]) + abs(start[1] - goal[1])
        max_k = size * size 
        
        for k in range(min_k, max_k + 1):
            
            with Glucose3() as solver:
                clauses = self.encode(problem, k)
                
                for clause in clauses:
                    solver.add_clause(clause)
                
                if solver.solve():
                    model = solver.get_model()
                    path = self.decode_path(model, problem, k)
                    end_time = time.time()
                    
                    return {
                        'path': path,
                        'nodes_expanded': k, 
                        'time': end_time - start_time,
                        'max_memory': len(clauses), 
                        'sat_vars': 0,
                        'sat_clauses': len(clauses)
                    }
        
        end_time = time.time()
        return {
            'path': None,
            'nodes_expanded': max_k,
            'time': end_time - start_time,
            'max_memory': 0
        }

    def to_var(self, r, c, t, size):
        return (t * size * size) + (r * size) + c + 1

    def encode(self, problem, k):
        clauses = []
        size = problem.size
        start = problem.start
        goal = problem.goal
        
        clauses.append([self.to_var(start[0], start[1], 0, size)])
        
        clauses.append([self.to_var(goal[0], goal[1], k, size)])
        
        for r in range(size):
            for c in range(size):
                if problem.grid[r][c] == 1:
                    for t in range(k + 1):
                        clauses.append([-self.to_var(r, c, t, size)])

        for t in range(k):
            for r in range(size):
                for c in range(size):
                    if problem.grid[r][c] == 1:
                        continue
                        
                    current_var = self.to_var(r, c, t, size)
                    
                    neighbors = problem.get_neighbors((r, c))
                    
                    if not neighbors:
                        clauses.append([-current_var])
                        continue
                        
                    transition_clause = [-current_var]
                    for nr, nc in neighbors:
                        transition_clause.append(self.to_var(nr, nc, t + 1, size))
                    
                    clauses.append(transition_clause)

        valid_cells = []
        for r in range(size):
            for c in range(size):
                if problem.grid[r][c] == 0:
                    valid_cells.append((r, c))
        
        for t in range(k + 1):
            for i in range(len(valid_cells)):
                for j in range(i + 1, len(valid_cells)):
                    r1, c1 = valid_cells[i]
                    r2, c2 = valid_cells[j]
                    v1 = self.to_var(r1, c1, t, size)
                    v2 = self.to_var(r2, c2, t, size)
                    clauses.append([-v1, -v2])

        return clauses

    def decode_path(self, model, problem, k):
        path = [None] * (k + 1)
        size = problem.size
        
        model_set = set(model)
        
        for t in range(k + 1):
            for r in range(size):
                for c in range(size):
                    var_id = self.to_var(r, c, t, size)
                    if var_id in model_set:
                        path[t] = (r, c)
                        break
        
        return path

if __name__ == "__main__":
    import sys
    import os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
    from src.problem import GridProblem

    p = GridProblem(5, seed=42)
    s = SATSolver()
    res = s.solve(p)
    print("SAT Path:", res['path'])

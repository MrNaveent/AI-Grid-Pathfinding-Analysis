import random

class GridProblem:
    def __init__(self, size, obstacle_probability=0.2, seed=None):
        self.size = size
        self.obstacle_probability = obstacle_probability
        
        if seed is not None:
            random.seed(seed)
        
        self.grid = [[0 for _ in range(size)] for _ in range(size)]
        
        self.start = (0, 0)
        self.goal = (size - 1, size - 1)
        
        self.generate_grid()
        
        self.grid[self.start[0]][self.start[1]] = 0
        self.grid[self.goal[0]][self.goal[1]] = 0

    def generate_grid(self):
        for r in range(self.size):
            for c in range(self.size):
                if random.random() < self.obstacle_probability:
                    self.grid[r][c] = 1

    def is_valid(self, position):
        r, c = position
        
        if r < 0 or r >= self.size:
            return False
        if c < 0 or c >= self.size:
            return False
            
        if self.grid[r][c] == 1:
            return False
            
        return True

    def get_neighbors(self, position):
        r, c = position
        neighbors = []
        
        if self.is_valid((r-1, c)):
            neighbors.append((r-1, c))
        if self.is_valid((r+1, c)):
            neighbors.append((r+1, c))
        if self.is_valid((r, c-1)):
            neighbors.append((r, c-1))
        if self.is_valid((r, c+1)):
            neighbors.append((r, c+1))
                
        return neighbors

    def print_grid(self, path=None):
        print(f"Grid Size: {self.size}x{self.size}")
        
        path_set = []
        if path is not None:
            path_set = path
        
        for r in range(self.size):
            line = ""
            for c in range(self.size):
                if (r, c) == self.start:
                    line += "S "
                elif (r, c) == self.goal:
                    line += "G "
                elif (r, c) in path_set:
                    line += "* "
                elif self.grid[r][c] == 1:
                    line += "# "
                else:
                    line += ". "
            print(line)

if __name__ == "__main__":
    p = GridProblem(10)
    p.print_grid()

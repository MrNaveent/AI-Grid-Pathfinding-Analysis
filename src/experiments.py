import time
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.problem import GridProblem
from src.solvers.a_star import AStarSolver
from src.solvers.sat_solver import SATSolver

def run_experiments():
    sizes = [5, 8, 10, 12]
    seeds = [42, 101, 202, 303, 404]
    
    results = []
    
    print("Starting experiments...")
    
    for size in sizes:
        for seed in seeds:
            print(f"Running Size {size}x{size}, Seed {seed}")
            
            p = GridProblem(size, obstacle_probability=0.2, seed=seed)
            
            astar = AStarSolver()
            res_a = astar.solve(p)
            
            results.append({
                'Algorithm': 'A*',
                'Size': size,
                'Seed': seed,
                'Time': res_a['time'],
                'PathLength': len(res_a['path']) if res_a['path'] else 0,
                'NodesExpanded': res_a['nodes_expanded'],
                'Memory': res_a['max_memory']
            })
            
            if size <= 12: 
                sat = SATSolver()
                try:
                    res_sat = sat.solve(p)
                    results.append({
                        'Algorithm': 'SAT',
                        'Size': size,
                        'Seed': seed,
                        'Time': res_sat['time'],
                        'PathLength': len(res_sat['path']) if res_sat['path'] else 0,
                        'NodesExpanded': res_sat['nodes_expanded'],
                        'Memory': res_sat['max_memory']
                    })
                except Exception as e:
                    print(f"Error in SAT: {e}")
            
    df = pd.DataFrame(results)
    
    if not os.path.exists('report_assets'):
        os.makedirs('report_assets')
        
    df.to_csv('report_assets/experiment_results.csv', index=False)
    print("Saved CSV.")
    
    make_plots(df)

def make_plots(df):
    df = df[df['PathLength'] > 0]
    
    plt.figure()
    for algo in ['A*', 'SAT']:
        data = df[df['Algorithm'] == algo]
        means = data.groupby('Size')['Time'].mean()
        plt.plot(means.index, means.values, marker='o', label=algo)
    
    plt.xlabel('Grid Size')
    plt.ylabel('Time (s)')
    plt.title('Runtime Comparison')
    plt.legend()
    plt.grid(True)
    plt.savefig('report_assets/runtime_comparison.png')
    
    plt.figure()
    for algo in ['A*', 'SAT']:
        data = df[df['Algorithm'] == algo]
        means = data.groupby('Size')['Memory'].mean()
        plt.plot(means.index, means.values, marker='o', label=algo)
        
    plt.xlabel('Grid Size')
    plt.ylabel('Memory Usage (Nodes / Clauses)')
    plt.title('Memory Comparison')
    plt.legend()
    plt.yscale('log')
    plt.grid(True)
    plt.savefig('report_assets/memory_comparison.png')

    print("Plots saved.")

if __name__ == "__main__":
    run_experiments()

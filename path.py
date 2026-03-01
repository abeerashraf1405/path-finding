import pygame
import random
import math
import time
import heapq

WIDTH = 800
HEIGHT = 900  
GRID_SIZE = 800
GRID_OFFSET = 0 

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (200, 200, 200)
GREEN = (0, 255, 0)      # Final Path
RED = (255, 0, 0)        # Visited
BLUE = (0, 0, 255)       # Start
PURPLE = (128, 0, 128)   # Goal
YELLOW = (255, 255, 0)   # Frontier
UI_BG = (30, 30, 30)
TEXT_COLOR = (255, 255, 255)

pygame.init()
FONT = pygame.font.SysFont("Consolas", 16)

# ========== NODE CLASS ==========
class Node:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.wall = False
        self.reset()

    def reset(self):
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None
        self.visited = False

    def __lt__(self, other):
        return self.f < other.f

# ========== HEURISTICS ==========
def manhattan(a, b):
    return abs(a.row - b.row) + abs(a.col - b.col)

def euclidean(a, b):
    return math.sqrt((a.row - b.row)**2 + (a.col - b.col)**2)

# ========== HELPER FUNCTIONS ==========
def get_neighbors(node, grid, rows, cols):
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    neighbors = []
    for dr, dc in directions:
        r, c = node.row + dr, node.col + dc
        if 0 <= r < rows and 0 <= c < cols and not grid[r][c].wall:
            neighbors.append(grid[r][c])
    return neighbors

def draw_ui(win, algo, heur_name, visited, cost, time_ms, dynamic):
    pygame.draw.rect(win, UI_BG, (0, GRID_SIZE, WIDTH, 100))
    metrics = [
        f"ALGO: {algo} | HEURISTIC: {heur_name} | DYNAMIC: {dynamic}",
        f"METRICS -> Visited: {visited} | Cost: {cost} | Time: {time_ms:.2f}ms",
        "CONTROLS: L-Click: Start/Goal/Wall | R-Click: Reset Node | [SPACE] Run | [C] Clear"
    ]
    for i, line in enumerate(metrics):
        text = FONT.render(line, True, TEXT_COLOR)
        win.blit(text, (20, GRID_SIZE + 15 + (i * 25)))

def draw_grid(win, grid, cell_size, frontier, path, start, goal):
    win.fill(WHITE)
    for row in grid:
        for node in row:
            color = WHITE
            if node.wall: color = BLACK
            elif node == start: color = BLUE
            elif node == goal: color = PURPLE
            elif node in path: color = GREEN
            elif node.visited: color = RED
            elif node in frontier: color = YELLOW
            
            pygame.draw.rect(win, color, (node.col * cell_size, node.row * cell_size, cell_size, cell_size))
            pygame.draw.rect(win, GREY, (node.col * cell_size, node.row * cell_size, cell_size, cell_size), 1)

# ========== SEARCH ALGORITHM ==========
def search(grid, start, goal, heuristic, algorithm, draw_func):
    if not start or not goal: return [], 0, 0, set()
    
    for row in grid:
        for node in row: node.reset()

    start.g = 0
    start.h = heuristic(start, goal)
    start.f = start.h if algorithm == "GBFS" else start.g + start.h

    open_set = []
    heapq.heappush(open_set, start)
    frontier_set = {start}
    visited_count = 0
    start_time = time.perf_counter()

    while open_set:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit()

        current = heapq.heappop(open_set)
        frontier_set.discard(current)

        if current == goal:
            path = []
            temp = goal
            while temp.parent:
                path.append(temp)
                temp = temp.parent
            return path[::-1], visited_count, (time.perf_counter() - start_time)*1000, frontier_set

        current.visited = True
        visited_count += 1

        for neighbor in get_neighbors(current, grid, len(grid), len(grid[0])):
            temp_g = current.g + 1
            
            if algorithm == "GBFS":
                if not neighbor.visited and neighbor not in frontier_set:
                    neighbor.parent = current
                    neighbor.h = heuristic(neighbor, goal)
                    neighbor.f = neighbor.h
                    heapq.heappush(open_set, neighbor)
                    frontier_set.add(neighbor)
            else: # A*
                if temp_g < neighbor.g:
                    neighbor.parent = current
                    neighbor.g = temp_g
                    neighbor.h = heuristic(neighbor, goal)
                    neighbor.f = neighbor.g + neighbor.h
                    if neighbor not in frontier_set:
                        heapq.heappush(open_set, neighbor)
                        frontier_set.add(neighbor)
        
        draw_func(frontier_set, [])
    return [], visited_count, 0, frontier_set

# ========== MAIN LOOP ==========
def main():
    rows = int(input("Enter Grid Dimension (e.g. 20): "))
    cols = rows 
    cell_size = GRID_SIZE // cols
    grid = [[Node(r, c) for c in range(cols)] for r in range(rows)]

    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Abeer's Pathfinding Visualizer")

    start = None
    goal = None
    algorithm, heur_func, dynamic_mode = "A*", manhattan, True
    path, frontier = [], set()
    metrics = (0, 0, 0.0)

    run = True
    while run:
        draw_grid(win, grid, cell_size, frontier, path, start, goal)
        draw_ui(win, algorithm, heur_func.__name__, metrics[0], metrics[1], metrics[2], dynamic_mode)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: run = False

            # Set Start, Goal, and Walls
            if pygame.mouse.get_pressed()[0]: 
                x, y = pygame.mouse.get_pos()
                if y < GRID_SIZE:
                    r, c = y // cell_size, x // cell_size
                    node = grid[r][c]
                    if not start and node != goal:
                        start = node
                    elif not goal and node != start:
                        goal = node
                    elif node != start and node != goal:
                        node.wall = True

            # Right Click to Reset a specific node
            if pygame.mouse.get_pressed()[2]:
                x, y = pygame.mouse.get_pos()
                if y < GRID_SIZE:
                    r, c = y // cell_size, x // cell_size
                    node = grid[r][c]
                    if node == start: start = None
                    if node == goal: goal = None
                    node.wall = False
                    node.reset()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r: # Random Map
                    for r in grid:
                        for n in r:
                            if n not in [start, goal]:
                                n.wall = random.random() < 0.3
                                n.reset()

                if event.key == pygame.K_c: # Clear All
                    start, goal = None, None
                    for r in grid:
                        for n in r: n.wall = False; n.reset()
                    path, frontier, metrics = [], set(), (0, 0, 0.0)

                if event.key == pygame.K_g: algorithm = "GBFS"
                if event.key == pygame.K_a: algorithm = "A*"
                if event.key == pygame.K_m: heur_func = manhattan
                if event.key == pygame.K_e: heur_func = euclidean
                
                if event.key == pygame.K_SPACE and start and goal:
                    def d_func(f, p): 
                        draw_grid(win, grid, cell_size, f, p, start, goal)
                        pygame.display.update()

                    full_path, visited, tm, front = search(grid, start, goal, heur_func, algorithm, d_func)
                    path, metrics = full_path, (visited, len(full_path), tm)
                    
                    if path:
                        curr_pos = start
                        for i, step in enumerate(path):
                            curr_pos = step
                            # Dynamic Obstacle Simulation
                            if random.random() < 0.1: 
                                r, c = random.randint(0, rows-1), random.randint(0, cols-1)
                                if grid[r][c] not in [curr_pos, goal]:
                                    grid[r][c].wall = True
                                    if grid[r][c] in path[i:]: # Re-plan
                                        new_p, v2, t2, f2 = search(grid, curr_pos, goal, heur_func, algorithm, d_func)
                                        path = path[:i] + new_p
                                        metrics = (visited + v2, len(path), tm + t2)
                            
                            draw_grid(win, grid, cell_size, set(), path, curr_pos, goal)
                            draw_ui(win, algorithm, heur_func.__name__, metrics[0], metrics[1], metrics[2], dynamic_mode)
                            pygame.display.update()
                            pygame.time.delay(30)

    pygame.quit()

if __name__ == "__main__":
    main()

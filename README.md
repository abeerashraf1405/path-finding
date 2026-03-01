# 🧭 Dynamic Pathfinding Agent (A* & Greedy Best-First Search)

## 📖 Project Overview
This project implements a **Dynamic Pathfinding Agent** capable of navigating a grid-based environment using informed search algorithms.

The system supports:

- Greedy Best-First Search (GBFS)
- A* Search
- Manhattan & Euclidean heuristics
- Dynamic obstacle spawning
- Real-time re-planning
- Interactive GUI visualization
- Performance metrics dashboard

The agent can adapt to randomly appearing obstacles while in motion and re-calculate paths efficiently when necessary.

---

## 🎯 Features

### ✅ Environment
- Dynamic grid size (user-defined rows & columns)
- Fixed start and goal nodes
- Random maze generation with adjustable obstacle density
- Interactive obstacle placement using mouse clicks
- No static `.txt` map files used

### ✅ Algorithms
- **Greedy Best-First Search (GBFS)**  
  Uses: `f(n) = h(n)`

- **A* Search**  
  Uses: `f(n) = g(n) + h(n)`

### ✅ Heuristics
- Manhattan Distance
- Euclidean Distance

### ✅ Dynamic Mode
- Random obstacles spawn while the agent is moving
- If obstacle blocks current path → automatic re-planning
- Efficient recalculation (only when necessary)

### ✅ Visualization
- 🟡 Frontier Nodes (Priority Queue)
- 🔵 Visited Nodes
- 🟢 Final Path
- ⚫ Walls

### ✅ Metrics Dashboard
- Nodes Visited
- Path Cost
- Execution Time (milliseconds)
- Active Algorithm & Heuristic

---

## 🖥️ Technologies Used

- Python 3.x
- Pygame Library

---
## Output
<img width="555" height="555" alt="image" src="https://github.com/user-attachments/assets/1ddee133-703f-4b1f-b428-ea9e14519254" />

---
## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/dynamic-pathfinding-agent.git
cd dynamic-pathfinding-agent

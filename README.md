# 🐢 Turtle Crossing Game

A classic **"Frogger"-style** game built with Python's Turtle module.
Guide your brave turtle across a busy road to safety.
With each successful crossing, the **level increases** and the cars get **faster**!

---

## 📑 Table of Contents

* [📸 Preview](#preview)
* [✨ Features](#features)
* [🎮 How to Play](#how-to-play)
* [🛠️ Technologies Used](#technologies-used)
* [🚀 Setup and Installation](#setup-and-installation)
* [📂 Code Structure](#code-structure)

---

## 📸 Preview

<img width="1120" height="875" alt="image" src="https://github.com/user-attachments/assets/14ca30fb-d064-4f5f-b94a-5696246f8a74" />


---

## ✨ Features

✅ **Player Control** – Smooth upward movement for the player turtle.
✅ **Randomized Cars** – Lanes of cars moving at different speeds are generated continuously.
✅ **Level Progression** – Advance to the next level with each successful crossing.
✅ **Increasing Difficulty** – Cars speed up as you level up.
✅ **Collision Detection** – The game instantly stops if the turtle collides with a car.
✅ **Live Scoreboard** – Keeps track of your current level in real-time.

---

## 🎮 How to Play

1. **Run the Game**
   Start the game by running:

   ```bash
   python main.py
   ```

2. **Move the Turtle**
   Use the **Up arrow key** to move forward.

3. **Dodge the Cars**
   Navigate carefully to avoid getting hit.

4. **Win the Level**
   Reach the **green finish line** at the top to advance to the next level.
   Good luck! 🏁

---

## 🛠️ Technologies Used

* **Python 3**
* **Turtle Graphics Module** (Standard Library)

---

## 🚀 Setup and Installation

No external dependencies — works with Python’s built-in libraries.

1. **Clone the repository**:

   ```bash
   git clone https://github.com/teederx/turtle_crossing_game.git
   ```

2. **Navigate to the project directory**:

   ```bash
   cd turtle_crossing_game
   ```

3. **Run the game**:

   ```bash
   python main.py
   ```

---

## 📂 Code Structure

<details>
<summary>Click to expand</summary>

The project is organized into clean, object-oriented modules:

| File             | Description                                                                                            |
| ---------------- | ------------------------------------------------------------------------------------------------------ |
| `main.py`        | Main entry point. Handles screen setup, game loop, and integrates all components.                      |
| `player.py`      | Defines the `Player` class for the user-controlled turtle. Handles movement and finish-line detection. |
| `car_manager.py` | Defines the `CarManager` class. Creates cars, moves them, and increases speed each level.              |
| `scoreboard.py`  | Defines the `Scoreboard` class. Displays current level and shows "Game Over" when needed.              |

</details>

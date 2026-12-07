"# INST326_Final_Project" 
Group Members: Lea, Dagem, Constantinos, Preston

# DungeonCrawler — INST 326 Final Project

An interactive, turn-based dungeon crawler RPG built in Python featuring a `tkinter` graphical user interface, dynamic room events, inventory management, and JSON save/load persistence.

## Repository Files

- `INST326_Final_Project_Game_Code.py` — Core `GameEngine` class handling player stats, room navigation, random events, combat, inventory limits, and saving/loading.
- `final_proj_screen_practice.py` — `tkinter` GUI (`Application` class) providing interactive screens for starting, exploring rooms, battling enemies, and restarting.
- `dungeon_data.json` — External JSON data file storing dungeon room connections and good/bad event pools.
- `test_save.json` — Sample save file storing player stats, current room, active event, visited rooms/events history, and inventory.

## How to Run the Program

1. Open your terminal (Mac/Linux) or Command Prompt (Windows) and navigate to the project folder:
   ```bash
   cd path/to/your-repo-folder
   ```
2. Run the main Python script (no third-party packages required; uses Python's built-in `json`, `random`, `sys`, and `tkinter` modules):
   ```bash
   python3 INST326_Final_Project_Game_Code.py
   ```

## How to Play & Interpret Output

- **Starting the Game:** Click **Begin** on the title screen to enter `Room 1` with `100 HP`.
- **Exploring Rooms:** Click a direction button (such as **Left** or **Forward**) to move between rooms. Each move logs your previous room and triggers a random event (`+ Health Boost`, `+ Strong Strikes`, `- Weak Strikes`, or `- Tanky Enemies`).
- **Combat:** When an enemy appears, choose your combat action to attack and reduce enemy HP to `0`. Winning awards XP and items; dropping to `0 HP` ends the run.
- **Inventory Management:** Hold up to `4` unique item types (maximum stack of `5` per item). Use or drop items to free space.
- **Saving & Loading:** Saving writes your current stats, room, active event, `prev_rooms` history, and inventory to a `.json` file so you can resume later.

## Annotated Bibliography

- **Stack Overflow — Multiple Screens in Tkinter (`[https://stackoverflow.com/a/70166046](https://stackoverflow.com/a/70166046)`)**: Referenced to structure frame switching and widget cleanup (`clear_frame`) when transitioning between the splash, room, combat, and end screens in `Application`.
- **TkDocs (`[https://tkdocs.com/](https://tkdocs.com/)`)**: Consulted for `tkinter` grid/pack layout configuration, `Label` text updates, and `Button` command callbacks.

## Attribution Table

| Method/function | Primary author | Techniques demonstrated |
| :--- | :--- | :--- |
| `GameEngine.save_game` | Lea Williams | `with` statements, `json.dump()` |
| `GameEngine.load_game` | Lea Williams | `json.load()` |
| `GameEngine.add_item_to_inventory` | Constantinos Marmaras | *[Add 7d technique]* |
| `GameEngine.drop_item` | Constantinos Marmaras | *[Add 7d technique]* |
| `GameEngine.navigate_room` | Dagem Worku | *[Add 7d technique]* |
| `Application.roomscreen` | Dagem Worku | *[Add 7d technique]* |
| `GameEngine.combat` | Preston Baldwin | *[Add 7d technique]* |
| `GameEngine.spawn_enemies` | Preston Baldwin | *[Add 7d technique]* |

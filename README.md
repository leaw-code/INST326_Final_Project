# INST326_Final_Project
Group Members: Lea Williams, Dagem Worku, Constantinos Marmaras, Preston Baldwin

# DungeonCrawler — INST 326 Final Project

A text-based adventure game written in Python where you explore rooms, collect items, and save your progress to a file.

## Repository Files

- `INST326_Final_Project_Game_Code.py` — Core `GameEngine` class and terminal game loop handling player stats, room navigation, adaptive room events, combat, inventory limits, and JSON saving/loading.
- `dungeon_data.json` — External JSON data file storing dungeon room connections and good/bad events.
- `savefile.json` — Save file storing player stats, current room, active event, visited rooms/events history, and inventory.

## How to Run the Program

1. Open your terminal (Mac/Linux) or Command Prompt (Windows) and navigate to the project folder:
   ```bash
   cd path/to/your-repo-folder
   ```
2. Run the main Python script:
   ```bash
   python3 INST326_Final_Project_Game_Code.py
   ```

## How to Play & Interpret Output

- **Starting the Game:** Enter your hero's name when prompted to start in `Room 1` with `100 HP`, `1 Health Potion`, and `1 Iron Sword`.
- **Main Menu Actions:** At each prompt, type the corresponding letter (`M`, `U`, `I`, `D`, `S`, `L`, or `Q`):
  - **Move (`M`):** Choose an available path (such as `Left` or `Forward`) to enter a new room. Moving logs your room history and triggers a random event (`+ Health Boost`, `+ Strong Strikes`, `- Weak Strikes`, or `- Tanky Enemies`).
  - **Combat:** Entering a new room triggers a turn-based battle. Defeating enemies awards XP and drops loot you can choose to pick up; dropping to `0 HP` ends the run. Players can choose Attack (`A`), Defend (`D`), Use (`U`) Health Potion, or Special Attack (`S`) (once per battle). Carrying an Iron Sword or Magic Shield automatically boosts damage/defense.
  - **Use (`U`), Inventory (`I`), & Drop (`D`):** Hold up to `4` unique item types (maximum stack of `5` per item). Use a `Health Potion` to restore `25 HP` or drop items to free inventory space.
  - **Save (`S`) & Load (`L`):** Save your current stats, room, visited room history (`prev_rooms`), and inventory to `savefile.json` so you can resume later.

## Annotated Bibliography

- **Python Software Foundation — `json` Module Documentation (`https://docs.python.org/3/library/json.html`)**: Referenced for serializing and deserializing game state dictionaries (`json.dump` and `json.load`) with UTF-8 encoding.
- **Python Software Foundation — `random` Module Documentation (`https://docs.python.org/3/library/random.html`)**: Consulted for generating randomized combat damage rolls, loot drops, and weighted room events.

## Attribution Table

| Method/function | Primary author | Techniques demonstrated |
| :--- | :--- | :--- |
| `save_game()` | Lea Williams | `with` statements, `json.dump()` |
| `load_game()` | Lea Williams | `json.load()` |
| `add_item_to_inventory()` | Constantinos Marmaras | Generator Expression |
| `drop_item()` | Constantinos Marmaras | Optional Parameter |
| `view_inventory()` | Constantinos Marmaras | Conditional Expression |
| `navigate_room()` | Dagem Worku | `f-strings containing expressions` |
| `update_event()` | Dagem Worku | `sequence unpacking` |
| `combat()` | Preston Baldwin | *[Add 7d technique]* |
| `create_enemies()` | Preston Baldwin | *[Add 7d technique]* |
| `calculate_player_damage()` | Preston Baldwin | *[Add 7d technique]* |
| `calculate_enemy_damage()` | Preston Baldwin | *[Add 7d technique]* |


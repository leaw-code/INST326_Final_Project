
import json, sys, random

class GameEngine:
    """
    Main game engine managing player state, rooms, and save files.
    """
    
    def __init__(self, name, world_data):
        """
        Initializes world_data, player, prev_rooms, room, event, and inventory.
        
        Team Member: Lea Williams, Dagem Worku
        """
        self.world_data = world_data
        self.player = {"Name": name, 
                       "HP": 100, 
                       }
        self.prev_rooms = {}
        self.room = "Room 1"
        self.event = "None"
        self.inventory = {"Health Potion": 1, "Iron Sword": 1}
        self.inv_capacity = 4
    

    def add_item_to_inventory(self, item) -> None:
        """
        Writer: Constnatinos Marmaras
        
        Adds a targeted item to the player’s inventory subject to carrying limits.

        Problem Solved:
            Manages items acquired by checking current inventory quantities, 
            enforcing a maximum stack limit of 5 per item type, 
            and updating item count dictionaries

        Args:
            item (str): string of the name to be added

        Side effects:
            Modifies the player’s inventory dictionary attribute to reflect 
            updated item counts
        """
        
        for items in self.inventory:
            if items == item:
                if self.inventory.get(item) < 5:
                    self.inventory[item] += 1
                    self.view_inventory()
        
        if item not in self.inventory:
            if len(self.inventory) < self.inv_capacity:
                self.inventory[item] = 1
                self.view_inventory()
            else:
                self.view_inventory()
                print(
                    f"Inventory capacity of {self.inv_capacity} has been reached. "
                    "If you wish to pick up this item, please drop something "
                    "from your inventory."
                    )
            
    def drop_item(self, item_to_drop, drop_all = False):
        """Drops an item of users choice from the inventory. Choice to drop
        everything in the users inventory

        Args:
            item_to_drop (str): Name of the item to be dropped
            drop_all (bool, optional): boolean for if everything in a users
            inventory will be dropped. Defaults to False.
        
        Side effects:
            Removes either one thing from the users inventory or removes
            everything from the users inventory
            
        Returns:
            str: Returns different strings based on what happens to the users
            inventory
        """
        if drop_all is True:
            self.inventory.clear()
            self.view_inventory()
            return f"Your inventory is now empty!"
        else:
            try:
                self.inventory[item_to_drop] -= 1
                if(self.inventory[item_to_drop] <= 0):
                    self.inventory.pop(item_to_drop)
                    self.view_inventory()
                    return (
                        f"That was the last {item_to_drop} you had. You have "
                        f"no more {item_to_drop} in your inventory"
                    )
                else:
                    self.view_inventory()
                    return (
                        f"Succesfully dropped 1 {item_to_drop} from your "
                        f"inventory. Current {item_to_drop} in inventory is now "
                        f"{self.inventory[item_to_drop]}"
                    )
            except KeyError:
                self.view_inventory()
                return (
                    f"{item_to_drop} is not something that you have in your "
                    f"inventory. Therefore, you cannot drop it."
                )
   
    def view_inventory(self):
        """
        Creates a representation of the inventory so the user can see their
        current inventory when adding or dropping an item
       
        Side effects: 
            prints a representation of the inventory for the user to see
            
        Returns:
            None
        """
        
        if not self.inventory:
            print("Your inventory is empty.")
            return
        for item, count in self.inventory.items():
            if count == 1:
                print(f"{count} {item}")
            else:
                print(f"{count} {item}s")
       
                                      

    # Lea Williams

    def save_game(self, file_path):
        """
        Saves the game's current variables to an external file so the game can 
        be continued later.
        
        Team Member: Lea Williams
        
        Techniques Claimed:
            - with statements
            - use of json.dump()
            
        Problem Solved:
            Saves the player’s progress, inventory, current room, active event, 
            and visited rooms/events history to a file so they can stop playing and continue later.

        Args:
            file_path (str): the destination file system path for the save file

        Returns:
            Bool: True if the game was saved successfully. False if a file writing error occurred.

        Side Effects:
            Creates or overwrites a file containing the player’s progress.

        """
        
        saved_inventory = {}
        
        for item, count in self.inventory.items():
            saved_inventory[item] = count
            
        save_data = {"player": self.player, "room": self.room, "prev_rooms": self.prev_rooms, "inventory": saved_inventory}
        
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(save_data, f, indent=4)
            return True
        except Exception:
            return False


    def load_game(self, file_path):
        """
        Loads a saved game from an external JSON file
        
        Team Member: Lea Williams
        
        Techniques Claimed:
            - with statements
            - use of json.load()
            
        Problem Solved:
            Restores the player's stats, current room, active event, visited rooms/events history, 
            and inventory so they can resume a previous session.   
                     
        Args:
            file_path (str): the file path of the saved JSON game file
            
        Returns:
            bool - True if the save file loaded successfully, False otherwise
            
        Side Effects:
            Overwrites self.player, self.room, and self.inventory with saved data
        """
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                loaded_data = json.load(f)
            
            self.player = loaded_data["player"]
            self.room = loaded_data["room"]
            self.prev_rooms = loaded_data.get("prev_rooms", {})
            self.inventory = loaded_data["inventory"]
            return True
        
        except FileNotFoundError:
            print("File not found")
            return False
    

    # Dagem Worku

    def navigate_room(self, direction):
        """
        Navigates a player from the current room to the next room based on 
        input, as well as determining a new event for the new room.
        
        Problem Solved: 
            Validates whether a path exists in the world map for a specified 
            direction and determines the player's next room location.
            
            Determines an event for next room location based on past events.
        
        Args:
            direction (str): Direction chosen by user (e.g "Forward", "Left")
            
        Side Effects:
            Appends room and event attributes to the prev_rooms dict (room:event).
            
            Updates the room attribute with the next room found from the 
            direction.
            
            Sets the event attribute to "None" before further checks.
            
            If game has not ended, the event for the next room is calculated and
            set to the event attribute.
        """
        good_events = self.world_data[1]["Good events"]
        bad_events = self.world_data[1]["Bad events"]
        
        try:
            self.world_data[0][self.room][direction]
        except KeyError:
            print("Invalid direction, try again.")
            return self.room
        
        self.prev_rooms.update({self.room:self.event})
        self.room = self.world_data[0][self.room][direction]
        self.event = "None"
        
        if self.world_data[0][self.room] == "End":
            print("""
                  Congratulations, you have won the game!
                  The game will reset now.
                  """)
            sys.exit()
        else:
            event_dif = 0
            for room in self.prev_rooms:
                event = self.prev_rooms[room]
                if event in good_events or event == "None": 
                    event_dif += 1
                else:
                    event_dif -= 1
            
            event_dif = abs(event_dif)
            
            final_dif = random.randint(0, 2 * (event_dif * 2))
            if final_dif > abs(event_dif):
                self.event = good_events[random.randint(0, len(good_events)-1)]
            else:
                self.event = bad_events[random.randint(0, len(bad_events)-1)]
                            
        print(f"Continuing to {self.room} with [{self.event}] event...")

      # Preston Baldwin

    def create_enemies(self, enemy_type, enemy_count):
        """
        Creates enemies with different health and damage attributes.

        Args:
            enemy_type (list[str] | str): Enemy names.
            enemy_count (int): Number of enemies to create.

        Returns:
            list: A list containing enemy dictionaries.
        """

        enemy_stats = {
            "Goblin": {"hp": 25, "damage": (5, 10)},
            "Skeleton": {"hp": 35, "damage": (7, 12)},
            "Orc": {"hp": 50, "damage": (10, 16)},
            "Corrupted Knight": {"hp": 65, "damage": (12, 18)}
        }

        if isinstance(enemy_type, str):
            enemy_type = [enemy_type]

        enemies = []

        for i in range(enemy_count):
            name = random.choice(enemy_type)

            stats = enemy_stats.get(
                name, {"hp": 30, "damage": (5, 15)}
            )

            enemy_hp = stats["hp"]

            # Tanky Enemies event increases enemy health
            if self.event == "- Tanky Enemies":
                enemy_hp += 10

            enemies.append({
                "type": name,
                "hp": enemy_hp,
                "damage": stats["damage"]
            })

        return enemies

    def calculate_player_damage(self, enemy, special=False):
        """
        Calculates damage dealt by the player.

        Args:
            enemy (dict): The enemy being attacked.
            special (bool): Whether the player uses a special attack.

        Returns:
            int: Total damage dealt.
        """

        damage = random.randint(10, 20)

        # Iron Sword increases player damage
        if self.inventory.get("Iron Sword", 0) > 0:
            damage += 5

        # Good and bad events affect player damage
        if self.event == "+ Strong Strikes":
            damage += 5

        elif self.event == "- Weak Strikes":
            damage -= 5

        # Special attacks deal double damage
        if special:
            damage *= 2

        # Critical hits have a chance to increase damage
        if random.randint(1, 100) <= 15:
            damage *= 2
            print("CRITICAL HIT!")

        return max(1, damage)

    def calculate_enemy_damage(self, enemy, defending=False):
        """
        Calculates damage dealt by an enemy.

        Args:
            enemy (dict): The attacking enemy.
            defending (bool): Whether the player is defending.

        Returns:
            int: Damage taken by the player.
        """

        damage = random.randint(
            enemy["damage"][0],
            enemy["damage"][1]
        )

        # Magic Shield reduces incoming damage
        if self.inventory.get("Magic Shield", 0) > 0:
            damage -= 3

        # Defending reduces incoming damage
        if defending:
            damage //= 2

        return max(1, damage)

    def combat(self, enemy_type: list[str] | str,
               enemy_count: int = 1) -> dict[str, float | str]:
        """
        Starts an interactive turn-based battle.

        Allows the player to attack, defend, use health potions,
        and perform a special attack.

        Args:
            enemy_type (list[str] | str): Name or category of enemies.
            enemy_count (int): Number of enemies in the battle.

        Returns:
            dict: Combat results including XP and item rewards.

        Side Effects:
            Updates player health and awards items to inventory.
        """
        if isinstance(enemy_type, str):
            enemy_type = [enemy_type]

        if not enemy_type or enemy_count <= 0:
            return {"xp": 0.0, "item": "None", "result": "Defeat"}

        # Choose one enemy type for the battle
        selected_enemy = random.choice(enemy_type)

        # Determine how many enemies spawn
        spawn_counts = {
            "Goblin": (3, 4),
            "Skeleton": (2, 3),
            "Orc": (1, 2),
            "Corrupted Knight": (1, 1)
        }

        min_count, max_count = spawn_counts.get(selected_enemy, (1, 1))
        enemy_count = random.randint(min_count, max_count)

        # Create enemies
        enemies = self.create_enemies(selected_enemy, enemy_count)

        # Special attack can only be used once per battle
        special_available = True

        # Health Boost event restores player health
        if self.event == "+ Health Boost":
            self.player["HP"] = min(100, self.player["HP"] + 35)
            print("The Health Boost event restored 15 HP!")

        print("\n========== BATTLE START ==========")

        for enemy in enemies:
            print(f"{enemy['type']} - {enemy['hp']} HP")

        # Continue fighting while both sides are alive
        while self.player["HP"] > 0 and len(enemies) > 0:

            print("\n========== PLAYER TURN ==========")
            print(f"Your HP: {self.player['HP']}")

            print("\nEnemies:")

            for i, enemy in enumerate(enemies):
                print(f"{i + 1}. {enemy['type']} - {enemy['hp']} HP")

            print("\nChoose your action:")
            print("[A] Attack")
            print("[D] Defend")
            print("[U] Use Health Potion")
            print("[S] Special Attack")

            action = input("Action: ").strip().lower()

            defending = False

            # Player attacks
            if action == "a" or action == "s":

                if action == "s" and not special_available:
                    print("You have already used your special attack!")
                    continue

                if len(enemies) > 1:
                    try:
                        target = int(input("Choose an enemy to attack: ")) - 1

                        if target < 0 or target >= len(enemies):
                            print("Invalid enemy selection.")
                            continue

                    except ValueError:
                        print("Please enter a valid number.")
                        continue

                else:
                    target = 0

                special = action == "s"

                damage = self.calculate_player_damage(
                    enemies[target], special
                )

                enemies[target]["hp"] -= damage

                if special:
                    special_available = False
                    print("You performed a SPECIAL ATTACK!")

                print(
                    f"You dealt {damage} damage to "
                    f"{enemies[target]['type']}!"
                )

                if enemies[target]["hp"] <= 0:
                    defeated = enemies.pop(target)
                    print(f"{defeated['type']} was defeated!")

            # Player defends
            elif action == "d":

                defending = True
                print("You prepare to defend against incoming attacks!")

            # Player uses a health potion
            elif action == "u":

                if self.inventory.get("Health Potion", 0) <= 0:
                    print("You don't have any Health Potions!")
                    continue

                if self.player["HP"] >= 100:
                    print("Your health is already full!")
                    continue

                self.player["HP"] = min(
                    100, self.player["HP"] + 25
                )

                self.inventory["Health Potion"] -= 1

                if self.inventory["Health Potion"] == 0:
                    del self.inventory["Health Potion"]

                print(
                    f"You used a Health Potion! "
                    f"HP: {self.player['HP']}"
                )

            else:
                print("Invalid action. Try again.")
                continue

            # Check if all enemies have been defeated
            if len(enemies) == 0:
                break

            # Enemy turn
            print("\n========== ENEMY TURN ==========")

            for enemy in enemies:

                enemy_damage = self.calculate_enemy_damage(
                    enemy, defending
                )

                self.player["HP"] -= enemy_damage

                print(
                    f"{enemy['type']} attacked you for "
                    f"{enemy_damage} damage!"
                )

                if self.player["HP"] <= 0:
                    self.player["HP"] = 0
                    print("You have been defeated!")
                    break

            print(f"\nYour remaining HP: {self.player['HP']}")

        # Determine battle outcome
        if self.player["HP"] <= 0:

            print("\n========== DEFEAT ==========")

            return {
                "xp": 0.0,
                "item": "None",
                "result": "Defeat"
            }

        # Award rewards for winning
        else:

            xp = float(enemy_count * 10)
            item = "Health Potion"

            print("\n========== VICTORY ==========")
            print(f"You defeated all enemies!")
            print(f"You earned {xp} XP!")
            print(f"You received a {item}!")

            self.add_item_to_inventory(item)

            return {
                "xp": xp,
                "item": item,
                "result": "Victory"
            }                      

if __name__ == "__main__":

    with open("dungeon_data.json", "r", encoding="utf-8") as f:
        world_json = json.load(f)

    dungeon_paths = world_json["dungeon_paths"]
    events = world_json["events"]
    
    name = input("Enter your hero's name: ")
    engine = GameEngine(name, (dungeon_paths, events))
    
    while engine.player["HP"] > 0:
        if engine.world_data[0][engine.room] == "End":
            print("Congratulations, you reached the end of the dungeon!")
            break
        
        print(f"{engine.room} | HP: {engine.player['HP']} | Event: {engine.event}")
        available_paths = list(engine.world_data[0][engine.room].keys())
        print("Available paths: ", ",".join(available_paths))
        
        choice = input("Choose an action: Move [M], Use [U], Inventory [I], Drop [D], Save [S], Load [L], Quit [Q]: ").strip().lower()
        
        if choice == "m":
            direction = input(f"Which direction ({'/'.join(available_paths)})? ").strip().capitalize()
            old_room = engine.room
            engine.navigate_room(direction)
            
            if engine.room != old_room:
                print("An enemy blocks your path!")
                result = engine.combat(
                    ["Goblin", "Skeleton", "Orc", "Corrupted Knight"],
                    enemy_count=1)     
                print(f"Battle Result: {result['result']} (+{result['xp']} XP)")   
                
                if result["result"] == "Victory":
                    loot = random.choice(["Iron Sword", "Health Potion", "Magic Shield"])
                    pick_up = input(f"The enemy dropped a {loot}! Pick it up? [Y/N]: ").strip().lower()
                    if pick_up == "y":
                        engine.add_item_to_inventory(loot)
                
                elif result["result"] == "Defeat":
                    print ("Game Over!")
                    break
        
        elif choice == "u":
            engine.view_inventory()
            item = input("Which item do you want to use? ").strip().title()
            if item == "Health Potion" and engine.inventory.get("Health Potion", 0) > 0:
                engine.player["HP"] = min(100, engine.player["HP"] + 25)
                engine.drop_item("Health Potion")
                print(f"You drank a Health Potion! HP is now {engine.player['HP']}.")
            elif item in engine.inventory:
                print(f"You equipped {item} for your next battle!")
            else:
                print("You don't have that item.")
                
        elif choice == "i":
            print("Your Inventory:")
            engine.view_inventory()
        
        elif choice == "d":
            item = input("Which item do you want to drop? ").strip().title()
            print(engine.drop_item(item))
        
        elif choice == "s":
            if engine.save_game("savefile.json"):
                print("Game saved successfully!")
            else:
                print("Save failed")
        
        elif choice == "l":
            if engine.load_game("savefile.json"):
                print("Game loaded successfully!")
                
        elif choice == "q":
            print("Thanks for playing!")
            break
        
        else:
            print("Invalid option. Please choose M, I, D, S, L, or Q")
    
    # # Fake player direction decisions
    # engine.navigate_room("Left")
    # # engine.navigate_room("Right")

    # if engine.save_game("test_save.json"):
    #     print("Game saved successfully!")
    # else:
    #     print("Save failed!")   
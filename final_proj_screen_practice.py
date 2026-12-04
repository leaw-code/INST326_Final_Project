import tkinter as tk, sys, random
from tkinter import Button,Label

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
                       "Inventory": {"Health Potion": 1, 
                                    "Iron Sword": 1}
                       }
        self.prev_rooms = {}
        self.room = "Room 1"
        self.event = "None"
        self.inventory = {}
        self.inv_capacity = 4
    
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

"""
Base code began from: https://stackoverflow.com/a/70166046 and tkdocs

Basic implementation of tkinter as a GUI with a resizable frame, multiple
screens, simple class implementation, and more. Tkdocs is frequently used as 
reference.

--Dagem Worku
"""

class Application(tk.Frame):
    def __init__(self, Game_engine, master=None):
        tk.Frame.__init__(self, master)
        self.grid()
        top=self.winfo_toplevel()
        self.Game_engine = Game_engine
        
        # The following allows for widgets/buttons to be automatically moved as the screen changes sizes
        top.rowconfigure(0, weight=1) 
        top.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)


    def clear_frame(self):
        for widget in window.winfo_children():
            widget.destroy()


    def splashscreen(self):
        self.clear_frame()
        label_1 = Label(window, text="! DungeonCrawler ! \n The Latest Hit New Game!")
        label_1.pack(pady=10)
        button_1 = Button(window, text="Begin", command=lambda: self.roomscreen())
        button_1.pack(pady=10)


    def roomscreen(self):
        self.clear_frame()
        label_1 = Label(window, text="Pick a room to enter...")
        label_1.pack(pady=10)
        
        rooms = self.Game_engine.world_data[0][self.Game_engine.room]
        r_buttons = {}
        
        if rooms:
            for room in rooms:
                r_buttons[room] = Button(window, text=f"{room} Room", command=lambda: self.battlescreen())
                r_buttons[room].pack(pady=10)
        

    def battlescreen(self):
        self.clear_frame()
        label_1 = Label(window, text="An Enemy has appeared!")
        label_1.pack(pady=10)
        
        # THIS IS WHERE I COULDNT GO FURTHER, THE IMPLEMENTATION OF A COMBAT CLASS HAS TO WORK HERE.
        button_1 = Button(window, text="Attack!", command=lambda: self.Game_engine.combat())
        button_1.pack(pady=10)
        
        
    def endscreen(self):
        self.clear_frame()
        button_2 = Button(window, text="Restart", command=lambda: self.splashscreen())
        button_2.pack(pady=10)
        label_2 = Label(window, text="Game Completed!")
        label_2.pack(pady=10)


if __name__ == "__main__":
    # Game Data (paths, rooms, events)
    dungeon_paths = {"Room 1": {"Left": "Room 2", "Forward": "Room 3"},
                    "Room 2": {"Right": "Room 4"},
                    "Room 3": {"Left": "Room 5"},
                    "Room 4": "End",
                    "Room 5": "End"
                    }

    events = {"Bad events": ["- Weak Strikes", "- Tanky Enemies"],
            "Good events": ["+ Strong Strikes", "+ Health Boost"]}
    
    window = Application(GameEngine("Hero", (dungeon_paths, events)))
    window.master.title("DungeonCrawler")

    window.splashscreen()
    window.mainloop()
    
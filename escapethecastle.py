# Welcome the player
print("=== ESCAPE THE CASTLE ===")
print("Welcome, adventurer!")
 
# Get information from the player
playerName = input("What is your name? ")
characterClass = input("What type of adventurer are you? ")
age = int(input("How old is your character? "))
 
# Set starting values
health = 100
gold = 20
inventory = []
 
# Display the character profile
print(f"\n=== YOUR CHARACTER ===")
print(f"Name: {playerName}")
print(f"Class: {characterClass}")
print(f"Age: {age}")
print(f"Health: {health}")
print(f"Starting Gold: {gold}")
#print(f"Has a key?: {has_key}")
 
# Begin the story
print(f"\n{playerName}, you wake up in a dark castle.")
print("You hear footsteps approaching...")
print("Your adventure is about to begin!")

# ==========================================
# ESCAPE THE CASTLE - SCENE 1: THE CELL
# ==========================================
 
# Introduce the scene to the player

def cell():
 
    print("\nYou wake up in a dark castle cell.")
    print("You can see a door, a window and an old bed.")

    has_key = False
    while has_key == False:
        choice = input("\nChoose to investigate the door, window or bed? ").lower()
        
        if choice == "door":
            print("You walk towards the door.")
            print("You try the handle, but the door is locked. You will need a key to open it")
        
        elif  choice == "window":
            print("You look through the window.")
            print("It is too small to escape through")
        
        elif choice == "bed":
            print("You look underneath the bed.")
            print("You find a small Iron Key")
            inventory.append("Iron Key")
            has_key = True
            
            print(f"\nThe key has been added to your inventory: {inventory}")
            print("You use the key to unlock the door")
        else:
            print("You decide not to investigate anything")

cell()
 
# ==========================================
# ESCAPE THE CASTLE - SCENE 2: THE CORRIDOR
# ==========================================
 
# Introduce the scene
print("\nYou enter a long, dark corridor.")
print("You notice an old wooden cabinet.")
 
choice = input("Do you want to open the cabinet? yes/no: ").lower()
 
if choice == "yes":
    print("You open the cabinet")
    print("Inside, you find a Rusty Dagger!")
    inventory.append("Rusty Dagger")
    print("You Pick up the dagger")
 
else:
    print("You leave the cabinet alone")
 
print(f"\nYour inventory: {inventory}")
 
if "Rusty Dagger" in inventory:
    print("You have a weapon to defend yourself")
else:
    print("You don't have a weapon yet")
 
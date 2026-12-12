"""
file name: char_create.py
author: Michael Stapleton
class: CIS 116
description: This is the start of a character creation system for our text based rpg. This might be merged into a
larger file with other code, but I am just trying to flesh something out in these 4 days we have left to develop this.
This is assumed to be the starting process within the program, welcoming the players to the game. It then gather's the player names and guides them through
character creation by asking them what role they want to be within the campaign. When they choose an option, the base stats that are attributed to the
Player class get modified per data from the role dictionary. At the current moment, I am not aware if the stats of each Player object(which are stored
in a dictionary) can be accessed, but I know that I am able to create a maximum of 4 individual player objects.
"""
class Player: #Basic Stats for Humans, and defines a player object that we can call stats from. Not currently in use.
    def __init__(self, name, role, hp_boost, mg_boost, str_boost, def_boost, stealth_boost, spd_boost, lk_boost):
        #using init to make player declaration simpler
        self.name = name
        self.level = 1
        self.role = role
        self.hp = 20 + int(hp_boost)
        self.magic = 10 + int(mg_boost)
        self.strength = 10 + int(str_boost)
        self.defense = 5 + int(def_boost)
        self.stealth = 10 + int(stealth_boost)
        self.speed = 10 + int(spd_boost)
        self.luck = 10 + int(lk_boost)

    def __str__(self):
        return f'Name: \"{self.name}\"\nRole: {self.role}\nHealth: {self.hp}\nStrength: {self.strength}\nDefense: {self.defense}\nStealth: {self.stealth}\nSpeed: {self.speed}\nLuck: {self.luck}\n'

    def announce_player(self):
        print(f"{self.name} has entered the battlefield!")


def num_players(players): #Function to gather how many characters can be controled and adds them to a dictionary
    num_players = int(input("How many adventerers have entered the cave? "))
    print(num_players)

    while num_players > 4 or num_players <= 0:
        if num_players > 4:
            print("The party only has room for 4. Wave goodbye to any extra members before entering the den.")
            num_players = int(input("How many adventerers have entered the cave? "))
        elif num_players <= 0:
            print("What's the matter, too chicken to enter the den? Gather your courage and enter.")
            num_players = int(input("How many adventerers have entered the cave? "))

    for i in range(num_players):
        n = input(f"What is Adventerer {i + 1}'s name? ")
        players[n] = {}

def role_buffs(p, roles, players): #Function to apply any buffs or debufs by role decision.
    role = int(input(f"Select {p}'s role: 1. Warrior, 2. Wizard, 3. Rogue, 4. Bard (Plese enter number option) ")) #This might be changed to account for a non int answer
    while role < 1 or role > 4:
        print("Invalid Option, Please choose from options 1 through 4.")
        role = int(input(f"Select {p}'s role: 1. Warrior, 2. Wizard, 3. Rogue, 4. Bard (Plese enter number option) "))

    #p_new = Player() #creation of a player object.
    #commenting out above line- only one establishment is needed.

    if role == 1:
        r = 'warrior'
    elif role == 2:
        r = 'wizard'
    elif role == 3:
        r = 'rogue'
    else:
        r = 'bard'

    #finalize stats for the new player.
    # p_new.Name = p
    # p_new.hp += roles[r]['hp_boost']
    # p_new.magic += roles[r]['mg_boost']
    # p_new.strength += roles[r]['str_boost']
    # p_new.defense += roles[r]['def_boost']
    # p_new.stealth += roles[r]['stealth_boost']
    # p_new.speed += roles[r]['spd_boost']
    # p_new.luck += roles[r]['lk_boost']

    #simplified code, uses init function in class to construct all character modifications in one line.
    p_new = Player(p, r, roles[r]['hp_boost'], roles[r]['mg_boost'], roles[r]['str_boost'], roles[r]['def_boost'], roles[r]['stealth_boost'], roles[r]['spd_boost'], roles[r]['lk_boost'])

    players[p] = p_new #adds new player to the players dictionary. Need to remember how to display the information, but I am currently too tired to try.







def main(): #This is gonna be an interesting start. Just starting to define classes and stuff like that.
    roles = { #Gonna add stat modifiers that are applied to the basic Player Class stats.
        'warrior': {'hp_boost': 10, 'mg_boost': -10, 'str_boost': 10, 'def_boost': 10, 'stealth_boost': -10, 'spd_boost': -5, 'lk_boost': 0},
        'wizard': {'hp_boost': -5, 'mg_boost': 10, 'str_boost': 0, 'def_boost': 0, 'stealth_boost': 0, 'spd_boost': 0, 'lk_boost': 0},
        'rogue': {'hp_boost': 0, 'mg_boost': 0, 'str_boost': -5, 'def_boost': -5, 'stealth_boost': 10, 'spd_boost': 10, 'lk_boost': 5},
        'bard': {'hp_boost': 0, 'mg_boost': 0, 'str_boost': -5, 'def_boost': 0, 'stealth_boost': -5, 'spd_boost': 0, 'lk_boost': 20}
    }

    players = {} #Dictionary to store Player information.

    print("Wecome to The Python's Den")
    num_players(players) #How many players

    for p in players: #Creates Player information for each player.
        role_buffs(p, roles, players)

    for player in players:
        print(players[player])
     #Test print statement used to test num_players() functionality. Does not currently display any Player stats, just the object ID.
    #I need to touch up on how Classes work.
    

main() #This is gonna be a wild ride to get done in 4 days.

"""
file name: char_creat.py
author: Michael Stapleton
class: CIS 116
description: This is the start of a character creation system for our text based rpg. This might be merged into a
larger file with other code, but I am just trying to flesh something out in these 4 days we have left to develop this.
May God help us.
"""

import math

num_players = 1



class Player: #Basic Stats for Humans, and defines a player object that we can call stats from. Not currently in use.
    def __init__(self, name, role, hp_boost, mg_boost, str_boost, def_boost, stealth_boost, spd_boost, lk_boost):
        #using init to make player declaration simpler
        self.name = name
        self.level = 1
        self.role = role
        self.hp = 20 + hp_boost
        self.max_hp = self.hp
        self.magic = 10 + mg_boost
        self.strength = 10 + str_boost
        self.defense = 5 + def_boost
        self.stealth = 10 + stealth_boost
        self.speed = 10 + spd_boost
        self.luck = 10 + lk_boost
        self.inventory = ["apple", "bit of twine"]

    def __str__(self):
        return f'Name: \"{self.name}\"\nRole: {self.role}\nHealth: {self.hp}\nMagic: {self.magic}\nStrength: {self.strength}\nDefense: {self.defense}\nStealth: {self.stealth}\nSpeed: {self.speed}\nLuck: {self.luck}\nInventory: {self.inventory}\n'

    def announce_player(self):
        print(f"{self.name} has entered the battlefield!")


class Enemy:
    def __init__(self, name, hp, magic, str, defense, stealth, speed, luck):
        self.name = name
        self.hp = hp * num_players
        self.max_hp = self.hp
        self.magic = magic
        self.strength = str * num_players
        self.defense = defense * num_players
        self.stealth = stealth
        self.speed = speed
        self.luck = luck


def check_validity(n, min, max):
    valid_number = False
    while valid_number == False:
        while n.isdigit() == False:
            n = input(f"Please enter a digit ({min}-{max})")
        if int(n) < min or int(n) > max:
            n = input(f"Invalid Option, Please choose from options {min} through {max}.")
        else:
            valid_number = True
    n = int(n)
    return n


def num_players_in_game(players): #Function to gather how many characters can be controled and adds them to a dictionary
    num_players = input("How many adventerers have entered the cave? ") #This might be changed to account for a non int answer
    valid_number = False
    while valid_number == False:
        while num_players.isdigit() == False:
            num_players = input("Please enter a digit (1-4)")
        if int(num_players) > 4:
            print("The party only has room for 4. Wave goodbye to any extra members before entering the den.")
            num_players = int(input("How many adventerers have entered the cave? "))
        elif int(num_players) <= 0:
            print("What's the matter, too chicken to enter the den? Gather your courage and enter.")
            num_players = int(input("How many adventerers have entered the cave? "))
        else:
            valid_number = True
    num_players = int(num_players)

    for i in range(num_players):
        n = input(f"What is Adventerer {i + 1}'s name? ")
        players[i + 1] = {}
        players[i + 1]["name"] = n
        #I need a way to have turn based for __ in players?
    print(players)

def role_buffs(index, p, roles, players): #Function to apply any buffs or debufs by role decision.
    role = input(f"Select {p}'s role: 1. Warrior, 2. Wizard, 3. Rogue, 4. Bard (Plese enter number option) ") #This might be changed to account for a non int answer
    valid_number = False
    while valid_number == False:
        while role.isdigit() == False:
            role = input("Please enter a digit (1-4)")
        if int(role) <= 0 or int(role) > 4:
            print("Invalid Option, Please choose from options 1 through 4.")
            role = input(f"Select {p}'s role: 1. Warrior, 2. Wizard, 3. Rogue, 4. Bard (Plese enter number option) ")
        else:
            valid_number = True
    role = int(role)
    #p_new = Player() #creation of a player object.

    if role == 1:
        r = 'warrior'
    elif role == 2:
        r = 'wizard'
    elif role == 3:
        r = 'rogue'
    else:
        r = 'bard'

    #simplified code, uses init function in class to construct all character modifications in one line.
    p_new = Player(p, r, roles[r]['hp_boost'], roles[r]['mg_boost'], roles[r]['str_boost'], roles[r]['def_boost'], roles[r]['stealth_boost'], roles[r]['spd_boost'], roles[r]['lk_boost'])

    players[index] = p_new #adds new player to the players dictionary. Need to remember how to display the information, but I am currently too tired to try.

def display_fight_scene(enemy, num_players, players, length_border, height_border):
    # for row in range(length_border):
    #     if row == 0 or row == length_border:
    #         for col in range(height_border):
    #             if col == 0 or col == height_border:
    #                 print("#",end="")
    #             else:
    #                 print(" ",end="")
    print("Display fight scene here ^")

def display_player_options(player):
    display_hp(player)
    print(f"{player.name}'s options:\n(1) Attack -|---            (2) Spell _-@-_\n(3) Dash ====>              (4) Inventory ((_))\n(5) Give up (>_<)")
    choice = input("")
    choice = check_validity(choice, 1, 5)
    #         function            min  max
        

def display_hp(player):
    #This displays an HP bar that produces different amounts of ")" based on hp compared to max HP.
    print("HP |",end="")
    health_bar = (20 * player.hp) // player.max_hp
    for i in range(health_bar):
        print(")",end="")
    print("|",end="")
    for i in range(20 - health_bar):
        print("~",end="")
    print(f"| {player.hp}/{player.max_hp}")
    

def main(): #This is gonna be an interesting start. Just starting to define classes and stuff like that.
    roles = { #Gonna add stat modifiers that are applied to the basic Player Class stats.
        'warrior': {'hp_boost': 10, 'mg_boost': -10, 'str_boost': 10, 'def_boost': 10, 'stealth_boost': -10, 'spd_boost': -5, 'lk_boost': 0},
        'wizard': {'hp_boost': -5, 'mg_boost': 10, 'str_boost': 0, 'def_boost': 0, 'stealth_boost': 0, 'spd_boost': 0, 'lk_boost': 0},
        'rogue': {'hp_boost': 0, 'mg_boost': 0, 'str_boost': -5, 'def_boost': -5, 'stealth_boost': 10, 'spd_boost': 10, 'lk_boost': 5},
        'bard': {'hp_boost': 0, 'mg_boost': 0, 'str_boost': -5, 'def_boost': 0, 'stealth_boost': -5, 'spd_boost': 0, 'lk_boost': 20}
    }

    players = {} #Dictionary to store Player information.

    print("Wecome to The Python's Den")
    num_players_in_game(players) #How many players

    for p in players: #Creates Player information for each player.
        role_buffs(p, players[p]["name"], roles, players)

    for player in players:
        print(players[player])

    goblin = Enemy("Goblin", 20, 0, 10, 10, 5, 8, 3)

    fight_sequence(goblin, players)
    #this is where the first fight will take place


     #Test print statement used to test num_players() functionality. Does not currently display any Player stats, just the object ID.
    #I need to touch up on how Classes work.
    
""" 
This is the battle simulator

It needs to factor in these characteristics:
    Level = 1
    hp = 20
    magic = 10
    strength = 10
    defense = 5
    stealth = 10
    speed = 10
    luck = 10
"""

"""
magic --> spells
strength --> attacks
defense --> defense
stealth --> dodge more effective
speed --> dash more effective
luck --> increased chance of escaping/critical hits

order: 
1. prompt battle
2. display ascii display of battle 
3. ask user for action
4. calculate who goes first
5. determine enemy's action
6. apply actions. Change variables.
7. Repeat until hp <= 0.


"""

#1. prompt battle
def fight_sequence(enemy, players):
    print(f"A {enemy.name} has approached!! BEWARE!!")

    turn = 1
    turns_elapsed = 0

    survive = False
    for player in players:
        if players[player].hp > 0:
            survive = True
    print(f"Survive = {survive}")
    while enemy.hp > 0 and survive == True:
        print("enemy hp is greater than zero")
        display_fight_scene(enemy, num_players, players, 100, 60)
        display_player_options(players[turn])

        
        
        survive = False
    print("")
    print("yoyoyo")



main() #This is gonna be a wild ride to get done in 4 days.



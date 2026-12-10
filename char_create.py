"""
file name: char_creat.py
author: Michael Stapleton
class: CIS 116
description: This is the start of a character creation system for our text based rpg. This might be merged into a
larger file with other code, but I am just trying to flesh something out in these 4 days we have left to develop this.
May God help us.
"""
class Player: #Basic Stats for Humans, and defines a player object that we can call stats from. Not currently in use.
    Level = 1
    hp = 20
    magic = 10
    strength = 10
    stealth = 10
    luck = 10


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




def main(): #This is gonna be an interesting start. Just starting to define classes and stuff like that.
    roles = { #Gonna add stat modifiers that are applied to the basic Player Class stats.
        'warrior': {},
        'wizard': {},
        'rogue': {},
        'bard': {}
    }

    players = {} #Dictionary to store Player information.

    print("Wecome to The Python's Den")
    num_players(players)
    print(players) #Test print statement used to test num_players() functionality.

main() #This is gonna be a wild ride to get done in 4 days.
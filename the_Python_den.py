"""
file name: char_creat.py
author: Michael Stapleton
class: CIS 116
description: This is the start of a character creation system for our text based rpg. This might be merged into a
larger file with other code, but I am just trying to flesh something out in these 4 days we have left to develop this.
May God help us.
"""
#Bugs: There is no removal of the "switch players" option with one player, so just don't press that one.

#For .isdigit()
import math
#for use of software D-20's
import random


#Global variables
num_players = 1
len_health_bar = 20
quit = False
dash_made = False
choice_made = False
switchout = False
turn = 1
#turn-effectively means which player is active- I lowk didn't want to change all its instances for readability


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
        self.closeness = 0
        self.exp = 0
        self.status = "alive"

    def levelup(self):
        self.level += 1
        self.hp += 1
        self.max_hp += 1
        self.magic += 1
        self.strength += 1
        self.defense += 1
        self.stealth += 1
        self.speed += 1
        self.luck += 1

    def __str__(self):
        return f'Name: \"{self.name}\"\nRole: {self.role}\nHealth: {self.hp}\nMagic: {self.magic}\nStrength: {self.strength}\nDefense: {self.defense}\nStealth: {self.stealth}\nSpeed: {self.speed}\nLuck: {self.luck}\nInventory: {self.inventory}\n'

    def announce_player(self):
        print(f"{self.name} has entered the battlefield!")


class Enemy:
    def __init__(self, name, level, hp, magic, str, defense, stealth, speed, luck, intelligence):
        self.name = name
        self.level = level
        self.role = "enemy"
        self.hp = hp * num_players
        self.max_hp = self.hp
        self.magic = magic
        self.strength = str * num_players
        self.defense = defense * num_players
        self.stealth = stealth
        self.speed = speed
        self.luck = luck
        self.intelligence = intelligence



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
            num_players = input("How many adventerers have entered the cave? ")
        elif int(num_players) <= 0:
            print("What's the matter, too chicken to enter the den? Gather your courage and enter.")
            num_players = input("How many adventerers have entered the cave? ")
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

def closeness_diagram(closeness):
    if closeness == 0:
        return "o - o"
    if closeness > 0:
        return "o|o"
    if closeness < 0:
        return "o - - - o"  

def closeness_word(closeness):
    if closeness == 0:
        return "near"
    if closeness > 0:
        return "engaged with"
    if closeness < 0:
        return "far from"

def display_player_options(player, enemy, players):
    #need global declaration
    global choice_made
    global quit
    global turn
    #displays info
    display_hp(player)
    for i in range(20):
        print(" ",end="")
    display_hp(enemy)
    print("")
    print(f"{player.name} is {closeness_word(player.closeness)} the {enemy.name}: {closeness_diagram(player.closeness)}")
    print(f"{player.name}'s options:\n(1) Attack -|---                            (2) Spell _-@-_\n(3) Dash ====>                              (4) Inventory ((_))\n(5) Switch to different Player <-- -->      (6) Give up (>_<)")
    
    #gets user input for choice
    choice = input("")
    choice = check_validity(choice, 1, 6)

    #in this block, this if/elif statements "choice values" match what the user inputs- different from the player_action 
    # function. it sort of "decodes" the actions until it has a simple action it can call by just saying a number for 
    # when it reaches the stage it actually has to do its intended action (this is because sometimes the enemy 
    # will go first like in pokemon)
    # If this was to be scaled, inventory items and partner switches would need to all be pre-given a choice "ID" 
    # for a choice that could be made.
    if choice == 1:
        #attack
        choice_made = True
        return 1
    elif choice == 2:
        #spell
        choice_made = True
        return 2
    elif choice == 3:
        #Dash
        which = input("(1) Dash forward ==>\n(2) Dash backward <==\n(3) Return to options")
        which = check_validity(which, 1, 3)

        while which == 1 and player.closeness == 1:
            print("You are already as close as you can be!")
            which = input("(1) Dash forward ==>\n(2) Dash backward <==\n(3) Return to options")
            which = check_validity(which, 1, 3)
        while which == 2 and player.closeness == -1:
            print("It would be unwise to move farther back!")
            which = input("(1) Dash forward ==>\n(2) Dash backward <==\n(3) Return to options")
            which = check_validity(which, 1, 3)
        if which == 1:
            choice_made = True
            return 3
        elif which == 2:
            choice_made = True
            return 4
    elif choice == 4:
        #Inventory
        print("Inventory:")
        for i in range(len(player.inventory)):
            print(f"{i+1}: {player.inventory[i]}")
        item = input(f"Which item would you like to use? (or input ({len(player.inventory) + 1}) to return to options)")
        item = check_validity(item, 1, len(player.inventory) + 1)
        if item != len(player.inventory) + 1:
            choice_made = True
            if player.inventory[item - 1] == "apple":
                return 5
            elif player.inventory[item - 1] == "bit of twine":
                return 6
    elif choice == 5:
        id = options_available_players(turn, players)
        return 50 + id
    elif choice == 6:
        choice_made = True
        quit = True
        


"""
Total choices:
1. attack
2. spell
3. dash forward
4. dash backward
5. Use apple
6. Use twine
7. switch characters 
8. exit
"""

def display_hp(player):
    #This displays an HP bar that produces different amounts of ")" based on hp compared to max HP.
    print(f"{player.name} ({player.role}) HP |",end="")
    health_bar = int(round((len_health_bar * player.hp) // player.max_hp))
    for i in range(health_bar):
        print(")",end="")
    print("|",end="")
    for i in range(len_health_bar - health_bar):
        print("~",end="")
    print(f"| {player.hp}/{player.max_hp}", end="")

def get_random_num(luck, maximum):
    random_nums = []
    for i in range(luck):
        random_nums.append(random.randint(1,maximum))
    return max(random_nums)

def dmg_calc_attack(atk_level, atk_strength, atk_luck, atk_stealth, atk_closeness, def_defense):
    return atk_level + (atk_strength / def_defense) + get_random_num(atk_luck, atk_strength) + (atk_stealth * atk_closeness)

def dmg_magic_attack(atk_level, atk_magic, atk_luck, def_magic):
    return atk_level + (atk_magic/def_magic) + get_random_num(atk_luck, int((atk_magic / 2) + atk_level))

def player_action(enemy, player, choice, players):
    global dash_made
    global turn
    global switchout


    dmg = 0

    if player.hp > 0:
        if choice == 1:
            #attack - high strength = chance of getting high added damage.
            dmg = dmg_calc_attack(player.level, player.strength, player.luck, player.stealth, player.closeness, enemy.defense)
            print_sword_dmg(player, enemy, dmg)

        elif choice == 2:
            #spell- magic does not have as high of a chance of being as effective but has potential to be extremely powerful as levels get higher.
            dmg = dmg_magic_attack(player.level, player.magic, player.luck, enemy.magic)
            print_fireball_dmg(player, enemy, dmg)


        elif choice == 3:
            #dash FORWARD
            player.closeness += 1
            print_dash(player, enemy, 1)
            dash_made = True

        elif choice == 4:
            player.closeness -= 1
            print_dash(player, enemy, -1)
            dash_made = True


        elif choice == 5:
            #Inventory
            print(f"{player.name} ate the apple! {player.name} gained 2 life!")
            player.hp += 2
            player.exp += 5
            if player.hp > player.max_hp:
                player.hp = player.max_hp
            player.inventory.remove("apple")

        elif choice == 6:
            print(f"You used the bit of twine to tie up your opponent! Your opponent cannot be speeedy!")
            enemy.strength -= 3
            enemy.speed = 0
            player.exp += 5
            player.inventory.remove("bit of twine")

        #Added 50 when deciding which to switch to- it's an arbitrary number to be added that serves as a
        # numerical signal that a player switch is happening, 
        # whilst encoding which player is to be switched to.

        # In other words, random number add to make it go big so code not confuse with little numbers
        elif choice == 51 or choice == 52 or choice == 53 or choice == 54:
            #switch players must be occuring
            for p in players:
                if p == choice - 50: #minus 50 gives correct "ID"
                    turn = p
                    print(f"{players[p].name} has been switched into battle!")
                    switchout = True
        elif choice == 55:
            print("")

        #applies damage that could have been set from attack or spell.
        if dmg < 0:
            dmg = 0
            #makes sure damage can't be negative.
        enemy.hp = enemy.hp - int(round(dmg))
        if enemy.hp < 0:
            enemy.hp = 0
        player.exp += dmg
        if (player.exp / 25) > player.level:
            player.levelup()
            print(f"{player.name} leveled up! Level: {player.level}")

def enemy_action(enemy, player):
    dmg = 0
    if enemy.hp > 0:
        if enemy.intelligence == 1:
            if player.closeness == -1 or player.closeness == 0:
                chance = random.randint(enemy.intelligence, 3)
                if chance == 3:
                    print(f"The {enemy.name} dashed at you!")
                    print_dash(enemy, player, 1)
                    player.closeness += 1
                else:
                    #attack - high strength = chance of getting high added damage.
                    dmg = dmg_calc_attack(enemy.level, enemy.strength, enemy.luck, enemy.stealth, player.closeness, player.defense)
                    print_sword_dmg(enemy, player, dmg)
            else:
                dmg = dmg_calc_attack(enemy.level, enemy.strength, enemy.luck, enemy.stealth, player.closeness, player.defense)
                print_sword_dmg(enemy, player, dmg)
                player.hp = player.hp - int(round(dmg))
        elif enemy.intelligence == 3:
            if player.role == "wizard" and player.closeness != 1:
                print(f"The {enemy.name} dashed at you!")
                print_dash(enemy, player, 1)
                player.closeness += 1
            elif player.role == "warrior" and player.closeness != -1:
                print(f"The {enemy.name} dashed away from you!")
                print_dash(enemy, player, -1)
                player.closeness -= 1
            else: 
                chance = random.randint(1,2)
                if chance == 1:
                    #bite with fangs
                    print("Python: Get a taste of these FANGS")
                    dmg = dmg_calc_attack(enemy.level, enemy.strength, enemy.luck, enemy.stealth, player.closeness, player.defense)
                    print_sword_dmg(enemy, player, dmg)  
                else:
                    #shoot firebreath
                    print("Python: HOW BOUT I HEAT THINGS UP WITH A FIIIIREBAAAALL")
                    dmg = dmg_magic_attack(enemy.level, enemy.magic, enemy.luck, player.magic)
                    print_fireball_dmg(enemy, player, dmg)  
                if dmg < 0:
                    dmg = 0
    player.hp = player.hp - int(round(dmg)) 
    if player.hp < 0:
        player.hp = 0                        



def options_available_players(current_key, players):
    global choice_made

    available_players = []
    for p in players:
        if current_key != p and players[p].hp > 0:
            available_players.append([p, players[p].name, players[p].role, players[p].hp, players[p].max_hp])
    for i in range(len(available_players)):
        print(f"Option {i + 1}: {available_players[i][1]} ({available_players[i][2]}) (HP: {available_players[i][3]}/{available_players[i][4]})")
    choice = input(f"Which player would you like to switch to? (or input ({len(available_players) + 1}) to return to choices)")
    choice = check_validity(choice, 1, len(available_players) + 1)
    if choice != len(available_players) + 1:
        choice_made = True
        return available_players[choice - 1][0]
    elif choice == len(available_players) + 1:
        return 5


def print_sword_dmg(player, enemy, dmg):
    print(f"{player.name} -|--- {enemy.name}  {round(dmg)} damage!")

def print_fireball_dmg(player, enemy, dmg):
    print(f"{player.name} --=>)) {enemy.name}  {round(dmg)} damage!")   

def print_dash(player, enemy, direction): 
    if direction == 1:
        print(f"{player.name} ====> {enemy.name}")
    else:
        print(f"{player.name} <==== {enemy.name}")


def main(): #This is gonna be an interesting start. Just starting to define classes and stuff like that.
    roles = { #Gonna add stat modifiers that are applied to the basic Player Class stats.
        'warrior': {'hp_boost': 10, 'mg_boost': -9, 'str_boost': 10, 'def_boost': 10, 'stealth_boost': -10, 'spd_boost': -5, 'lk_boost': 0},
        'wizard': {'hp_boost': -5, 'mg_boost': 10, 'str_boost': 0, 'def_boost': 0, 'stealth_boost': 0, 'spd_boost': 0, 'lk_boost': 0},
        'rogue': {'hp_boost': 0, 'mg_boost': 0, 'str_boost': -5, 'def_boost': -4, 'stealth_boost': 10, 'spd_boost': 10, 'lk_boost': 5},
        'bard': {'hp_boost': 0, 'mg_boost': 0, 'str_boost': -5, 'def_boost': 0, 'stealth_boost': -5, 'spd_boost': 0, 'lk_boost': 20}
    }

    players = {} #Dictionary to store Player information.

    print("Wecome to The Python's Den")
    num_players_in_game(players) #How many players

    for p in players: #Creates Player information for each player.
        role_buffs(p, players[p]["name"], roles, players)

    for player in players:
        print(players[player])

    goblin = Enemy("Goblin", 1, 20, 1, 10, 10, 5, 8, 3, 1)

    fight_sequence(goblin, players)

    #reset health
    if quit == False:
        for p in players:
            players[p].hp = players[p].max_hp
        #this is where the first fight will take place
        next = 0
        while next != 1 and next != 2:
            for p in players:
                players[p].hp = players[p].max_hp
                players[p].status = "alive"
            next = input("Would you like to continue and fight the big boss python?\n(1) Yes              (2) No              (3) Fight Goblin again")
            next = check_validity(next, 1, 3)
            if next == 3:
                goblin = Enemy("Goblin", 1, 20, 1, 10, 10, 5, 8, 3, 1)
                fight_sequence(goblin, players)
        if next == 1:
            python = Enemy("Boss Python", 10, 200, 10, 20, 20, 5, 50, 20, 3)
            fight_sequence(python, players)

    print("Thanks for playing!")

     #Test print statement used to test num_players() functionality. Does not currently display any Player stats, just the object ID.
    #I need to touch up on how Classes work.
    
""""
This is the battle simulator: 

order: 
1. prompt battle
2. display ascii display of battle 
3. ask user for action
4. calculate who goes first
5. determine enemy's action
6. apply actions. Change variables.
7. Repeat until hp <= 0.


"""
def select_new_player(players):
    global turn
    global quit

    #give terminal setup
    print("")
    print(f"{players[turn].name} has fallen! Choose another member to continue the journey!")
    print("")

    #make sure to not include recently dead player
    players[turn].status = "dead"

    current_key = turn

    available_players = []
    for p in players:
        if current_key != p and players[p].status == "alive":
            available_players.append([p, players[p].name, players[p].role, players[p].hp, players[p].max_hp])
    for i in range(len(available_players)):
        print(f"Option {i + 1}: {available_players[i][1]} ({available_players[i][2]}) (HP: {available_players[i][3]}/{available_players[i][4]})")
    choice = input(f"Which player would you like to switch to? (or input ({len(available_players) + 1}) to exit)")
    choice = check_validity(choice, 1, len(available_players) + 1)
    if choice != len(available_players) + 1:
        turn = available_players[choice - 1][0]
    else:
        quit = True





#1. prompt battle
def fight_sequence(enemy, players):
    global choice_made
    global dash_made 
    global turn
    global switchout
    global quit

    print(f"A {enemy.name} has approached!! BEWARE!!")

    turns_elapsed = 0
    choice = 0

    players_alive = False
    for player in players:
        if players[player].hp > 0:
            players_alive = True

    while enemy.hp > 0 and players_alive == True and quit == False:
        while players[turn].hp > 0 and enemy.hp > 0 and quit == False:
            #Loop of an individual battle, repeating turns until monster is dead or all players are dead
            choice_made = False
            dash_made = False
            while choice_made == False:
                display_fight_scene(enemy, num_players, players, 100, 60)
                choice = display_player_options(players[turn], enemy, players)
            if switchout == True:
                enemy_action(enemy, players[turn])
                switchout = False
            elif enemy.speed > players[turn].speed:
                #if the enemy is faster, they go first.
                enemy_action(enemy, players[turn])
                player_action(enemy, players[turn], choice, players)
            elif players[turn].speed >= enemy.speed:
                #if the player is faster, they go first.
                player_action(enemy, players[turn], choice, players)
                #if the player dashed close up or far away, and they are faster, the enemy doesn't get a hit. If they dash to middle, the enemy gets a hit.
                if dash_made == False or (dash_made == True and players[turn].closeness == 0):
                    enemy_action(enemy, players[turn])
                elif dash_made == True and players[turn].closeness == 1:
                    print(f"You struck the {enemy.name} before it could get a hit!")
                elif dash_made == True and players[turn].closeness == -1:
                    print(f"You avoided the {enemy.name}'s hit!")
                dash_made = False
                #so that the dash resets for next choice

            #make sure that select new player doesn't trigger if whole party is dead.


        if enemy.hp > 0 and not quit and players_alive:
            select_new_player(players)

    #check to make sure it doesn't play congratulations message after losing
 


    if enemy.hp <= 0 and players_alive:
        print(f"CONGRATULATIONS!! YOU HAVE SLAYED THE {enemy.name}!")
        display_hp(players[turn])
        for i in range(20):
            print(" ",end="")
        display_hp(enemy)
        print("")
    else:
        print("Better luck next time... try to level up your players!")
        display_hp(players[turn])
        for i in range(20):
            print(" ",end="")
        display_hp(enemy)
        print("")


main() #This is gonna be a wild ride to get done in 4 days.



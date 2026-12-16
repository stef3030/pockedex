import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding = "utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)


for pokemon in data:
   print (pokemon["name"])

Language = input('what language would you like to continue in?:')
for pokemon in data:
   if Language in pokemon["name"]:
    print (pokemon["name"][Language])
def pokemon_type():
   found = []
   Types = input("what pokemon type are you looking for?:")    

   for pokemon in data:
      for stuff in pokemon["type"]:
         if stuff.lower() == Types.lower():
            found.append(pokemon["name"][Language])

   if len(found) > 0:
      print(found)
   else:
      print("nothing found under that type")


moves = open("./moves.json", encoding = "utf8")
data2= json.load(moves)

def pokemon_search():
   found2 = []
   search = input("what pokemon are you looking for?:").lower()

   for pokemon in data:
      if search in pokemon["name"][Language].lower():
         found2.append(pokemon["name"][Language])

   if len(found2) > 0:
      print(found2)
   else:
      print("not found")


def pokemon_moves():
   charactermoves = input("search for a pokemon:").lower()
   pokemon_types = []

   for pokemon in data:
      if charactermoves == pokemon["name"][Language].lower():
         pokemon_types = pokemon["type"]

   if len(pokemon_types) == 0:
      print("pokemon not found")
      return

   found_moves = []

   for move in data2:
      if move["type"].lower() in [t.lower() for t in pokemon_types]:
         found_moves.append(move["ename"])

   if len(found_moves) > 0:
      print("Moves this Pokemon could learn:", found_moves)
   else:
      print("No moves found for this Pokemon's types.")
      
pokemon_type()
pokemon_search()
pokemon_moves()



#loop for the love of God
#then inside the loop LOOK AT THWE TYPES
#hank sit down

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# Add a language choice feature and print the pokemons name based on the user input

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user

#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 


#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!


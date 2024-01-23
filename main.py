name = "John"
icon = ":)" # Icon can by modified with any kind of emoji.
print(f"Welcome {name}! {icon}") # You are able to change {name}, welcome and {name} without any type of syntax error.
namelist = ['TEO','tampakis','nao','josh'] # Namelist which is basically saved on a sql server BUT is is also usable here.
print(f"Welcome {namelist[0]}!") # With that command a new message is sended to the persons who are incuded in the namelist.
print(f"Welcome {namelist[1]}!") # We save multiple data with that command.  
print(f"Welcome {namelist[2]}!") # We save multiple data with that command.
print(f"Welcome {namelist[3]}!") # -//- /--/ We save multiple data with that command.
agelist= [52,15,15,15]
print(f"Welcome {namelist[0]}! you are {agelist[0]} years old") # With that command a new message is sended to the persons who are incuded in the namelist.
print(f"Welcome {namelist[1]}! you are {agelist[1]} years old") # We save multiple data with that command.  
print(f"Welcome {namelist[2]}! you are {agelist[2]} years old") # We save multiple data with that command.
print(f"Welcome {namelist[3]}! you are {agelist[3]} years old") # -//- /--/ We save multiple data with that command.
agelist[0] = 45
print(f"Welcome {namelist[0]}! you are {agelist[0]} years old") # Second similar command line so as to modify a user's asset.

namelist = ['TEO','tampakis','nao','josh']
for name in namelist:
    print(f"Welcome {name}")
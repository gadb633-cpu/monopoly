from inputs.inputs import get_num,get_str

def add_players(players):
    num_players = get_num("enter nums players")
    for n in range(num_players):
        new_player = {"name":get_str(f"player{n} enter your name"),"balance":1500,"location":0,"prison":False}
        players.append(new_player)
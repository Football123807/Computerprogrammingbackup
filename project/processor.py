def goals_per_game(player):
    return player['goals'] / player['matches'] 

def assists_per_game(player):
    return player['assists'] / player['matches']

def goals_and_assists_per_game(player):
    return (player['goals'] + player['assists']) / player['matches']
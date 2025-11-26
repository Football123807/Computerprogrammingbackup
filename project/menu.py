def main_menu(data):
    print("Player stats per game:\n")
    for player in data:
        gpg =  player['goals'] / player['matches']
        apg =  player['assists'] / player['matches']
        gapg = (player['goals'] + player['assists']) / player['matches']
        print(player['name'])
        print(f"Goals per game: {gpg:.2f}")
        print(f"Assists per game: {apg:.2f}") 
        print(f"Goals + Assists per game: {gapg:.2f}")


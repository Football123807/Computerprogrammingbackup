def main_menu(data):
    print("Player stats per game:\n")
    for player in data:
        goals_per_game =  player['goals'] / player['matches']
        assists_per_game =  player['assists'] / player['matches']
        goals_and_assists_per_game = (player['goals'] + player['assists']) / player['matches']
        print(player['name'])
        print(f"Goals per game: {goals_per_game:.2f}")
        print(f"Assists per game: {assists_per_game:.2f}") 
        print(f"Goals + Assists per game: {goals_and_assists_per_game:.2f}")
def add_player(data):
    name = input("Enter player name: ").strip()
    try:
        goals = int(input("Enter number of goals: ").strip())
        assists = int(input("Enter number of assists: ").strip())
        matches = int(input("Enter number of matches: ").strip())
    except ValueError:
        print("Invalid input. Please enter integer values for goals, assists, and matches.")
        return

    data.append({'name': name, 'goals': goals, 'assists': assists, 'matches': matches})
    print(f"Player {name} added successfully.")

def main_menu(data):
    while True:
        print("\nMenu:")
        print("1. View Player Stats")
        print("2. Add New Player")
        print("3. Exit")
        print("4. View Top Scorer")
        print("5. View Top Assister")
        choice = input("Select an option (1-5): ").strip()

        if choice == '1':
            print("Player stats per game:\n")
            for player in data:
                goals_per_game =  player['goals'] / player['matches']
                assists_per_game =  player['assists'] / player['matches']
                goals_and_assists_per_game = (player['goals'] + player['assists']) / player['matches']
                print(player['name'])
                print(f"Goals per game: {goals_per_game:.2f}")
                print(f"Assists per game: {assists_per_game:.2f}") 
                print(f"Goals + Assists per game: {goals_and_assists_per_game:.2f}")
        
        elif choice == '2':
            add_player(data)
        
        elif choice == '3':
            print("Exiting the program.")
            break
        
        elif choice == '4':
            if not data:
                print("No player data available.")
            else:
                top_scorer=max(data, key=lambda p: p['goals'] / p['matches'])
                goals_per_game= top_scorer['goals'] / top_scorer['matches']
                print(f"Top Scorer: {top_scorer['name']} with {goals_per_game:.2f} goals per game.")
        
        elif choice == '5':
            if not data:
                print("No player data available.")
            else:
                top_assister=max(data, key=lambda p: p['assists'] / p['matches'])
                assists_per_game= top_assister['assists'] / top_assister['matches']
                print(f"Top Assister: {top_assister['name']} with {assists_per_game:.2f} assists per game.")
        
        else:
            print("Invalid choice. Please select a valid option.")    

             
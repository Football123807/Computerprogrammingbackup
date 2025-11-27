def load_file(filename):
    
    try:
        with open(filename, 'r') as file:
            lines= file.readlines()
            players=[]
            for line in lines:
                line=line.strip()
                if not line:
                    continue
                parts= line.split(',')
                if len(parts)!=4:
                    continue
                name= parts[0].strip()
                goals= parts[1].strip()
                assists= parts[2].strip()
                matches= parts[3].strip()
                try:
                    goals= int(goals)
                    assists= int(assists)
                    matches= int(matches)
                except ValueError:
                    continue
                players.append({'name': name, 'goals': goals, 'assists': assists, 'matches': matches })
            return players

    except FileNotFoundError:
        return None    
                
   
import sys 
from data_loader import load_file
from menu import main_menu

def main():
    if len(sys.argv)<2:
        print("Usage:python main.py <filename>")
        return
    
    filename = sys.argv[1]

    data = load_file(filename)

    if data is None:
        print(f"Failed to load data from {filename}")
        return
    main_menu(data)

if __name__ == "__main__": 
    main()


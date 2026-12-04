"""
This program adds togehter numbers typed by the user (using the input() function) and after each number prints the current value of the sum. I f what the user typed is not a number , it prints a warning and contiunes. If the user typed Q or q, the program terminates.
"""

sum = 0 
while True:
    wejscie = input("Podaj liczbę (albo 'Q' żeby zakończyć): ")
    if wejscie == 'Q':
        print("Koniec programu")
        break
    try:
        liczba = float(wejscie)
        sum += liczba
        print(sum)
    except ValueError:
        print("Warrning: It is not a number")
    

def najvacsi_prvok(zoznam):
    if not zoznam:
        return None  
    najvacsi = zoznam[0]
    for cislo in zoznam:
        if cislo > najvacsi:
            najvacsi = cislo
    return najvacsi
if __name__ == "__main__":
    print(najvacsi_prvok([4, 1, 5, 27, 7, 12])) 

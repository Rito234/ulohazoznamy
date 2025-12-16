def index_najmensieho(zoznam):
    if not zoznam:
        return None  
    index_min = 0
    for i in range(1, len(zoznam)):
        if zoznam[i] < zoznam[index_min]:
            index_min = i
    return index_min
if __name__ == "__main__":
    print(index_najmensieho([4, 1, 5, 27, -7, 12]))  

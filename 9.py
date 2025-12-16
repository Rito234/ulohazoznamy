def je_usp(z):
    return z == sorted(z)
if __name__ == "__main__":
    print(je_usp([1, 5, 7, 12])) 
    print(je_usp([4, 1, 5, 2, 7, 12])) 

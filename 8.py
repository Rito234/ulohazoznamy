import math
def ludolf(n):
    if n > 15:
        return False
    return [round(math.pi, i) for i in range(1, n + 1)]
if __name__ == "__main__":
    print(ludolf(6))

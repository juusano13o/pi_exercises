from math import fmod

n = int(input("Type n: "))

def findMax(n):
  return int(fmod((pow(n, 3) + n) / 2, 2023))

print(findMax(n))
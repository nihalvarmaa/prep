

# Complete the solve function below.
def solve(s):
    return " ".join(i[0].upper() + i[1:] if i else "" for i in s.split(" "))


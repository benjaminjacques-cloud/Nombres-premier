from math import sqrt

#### Fonction secondaire

def isprime(p):

    # Un nombre < 2 n'est pas premier
    if p < 2:
        return False

    # On teste tous les diviseurs de 2 à sqrt(p)
    for k in range(2, int(sqrt(p)) + 1):
        if p % k == 0:
            return False

    return True

def potencia(a, b):
    """Calcula a potência de a elevado a b."""
    return a ** b   


def raiz_quadrada(x):
    """Calcula a raiz quadrada de x."""
    return x ** 0.5

def fatorial(n):
    """Calcula o fatorial de n."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n - 1)
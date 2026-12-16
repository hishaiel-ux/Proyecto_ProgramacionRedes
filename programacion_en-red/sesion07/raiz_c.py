def f(x,n):
    y = x*x - n
    return y

def raiz(a,b,nn):
    error = 0.0001
    if f(a,nn)*f(b,nn) < 0:
        m = (a+b)/2
        e = b - a
        if f(m, nn) == 0 or e < error:
            return m
        elif f(a,nn)*f(m,nn) < 0:
            b = m
            return raiz(a,b,nn)
        else:
            a=m
            return raiz(a,b,nn)

    else:
        print("Error... no se encuentra en el rango la solucion")
        return -1
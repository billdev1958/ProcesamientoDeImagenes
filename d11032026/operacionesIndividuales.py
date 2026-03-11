import cv2
import numpy as np

def umbral (p, u):
    if len(p.shape) == 3:
        p = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY)

    q  = np.zeros(p.shape, dtype=np.uint8)
    for i in range(p.shape[0]):
            for j in range(p.shape[1]):
                if p[i, j] <= u:
                    q[i, j] = 0
                else:
                    q[i, j] = 255
    return q

p = cv2.imread('../images/michael.webp')

q = umbral(p, 90)

cv2.imshow('Original', p)
cv2.imshow('Umbral', q)
cv2.waitKey(0)
cv2.destroyAllWindows()

def umbralIntervaloBinario (p, u1, u2):
    if len(p.shape) == 3:
        p = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY)

    q  = np.zeros(p.shape, dtype=np.uint8)
    for i in range(p.shape[0]):
            for j in range(p.shape[1]):
                if p[i, j] >= u1 and p[i, j] <= u2:
                    q[i, j] = 255
                else:
                    q[i, j] = 0
    return q

p = cv2.imread('../images/michael.webp')
q = umbralIntervaloBinario(p, 50, 150)
cv2.imshow('Umbral Intervalo Binario', q)
cv2.waitKey(0)
cv2.destroyAllWindows()


def umbralEscalaGrises (p, u1, u2):
    if len(p.shape) == 3:
        p = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY)

    q  = np.zeros(p.shape, dtype=np.uint8)
    for i in range(p.shape[0]):
            for j in range(p.shape[1]):
                if p[i, j] <= u1 or p[i, j] >= u2:
                    q[i, j] = 255
                else:
                    q[i, j] = p[i, j]
    return q

p = cv2.imread('../images/michael.webp')
q = umbralEscalaGrises(p, 40, 190)
cv2.imshow('Umbral Escala de Grises', q)
cv2.waitKey(0)
cv2.destroyAllWindows()

## TODO: operador de extensión
def operadorDeExtension (p, u1, u2):
    if len(p.shape) == 3:
        p = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY)

    q  = np.zeros(p.shape, dtype=np.uint8)
    for i in range(p.shape[0]):
            for j in range(p.shape[1]):
                if p[i, j] <= u1 or p[i, j] >= u2:
                    q[i, j] = 255
                else:
                    q[i, j] = p[i, j]
    return q

p = cv2.imread('../images/michael.webp')
q = operadorDeExtension(p, 40, 190)
cv2.imshow('Operador de Extensión', q)
cv2.waitKey(0)
cv2.destroyAllWindows()

## TODO: operador de reducción de nivel de gris
def operadorReduccionDeNivelDeGris (p, u1, u2):
    if len(p.shape) == 3:
        p = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY)

    q  = np.zeros(p.shape, dtype=np.uint8)
    for i in range(p.shape[0]):
            for j in range(p.shape[1]):
                if p[i, j] <= u1 or p[i, j] >= u2:
                    q[i, j] = 255
                else:
                    q[i, j] = p[i, j]
    return q

p = cv2.imread('../images/michael.webp')
q = operadorReduccionDeNivelDeGris(p, 40, 190)
cv2.imshow('Operador de Reducción de Nivel de Gris', q)
cv2.waitKey(0)
cv2.destroyAllWindows()

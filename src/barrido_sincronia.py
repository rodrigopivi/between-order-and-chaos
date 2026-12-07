"""Barrido hacia la hipersincronía: W(l) = (1-l)·W_modular + l·W_uniforme.
l = 0: red modular; l = 1: todas las unidades iguales (orden total).
Se combina con el lado del caos (ganancia alta) para recorrer todo el eje."""
import numpy as np
import pci_sintetico as P

Wm, Wu = P.red("modular"), P.red("uniforme")
print("Hacia el orden (g = 1.2, mezcla con red uniforme)")
for l in [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]:
    W = (1 - l) * Wm + l * Wu
    k, i, d, a = P.pci_sim(W, 1.2)
    print(f"  l = {l:4.2f}   K = {k:.3f}   integración = {i:.2f}   diferenciación = {d:.2f}")
print("Hacia el caos (l = 0, ganancia alta)")
for g in [1.2, 2.5, 5.0, 8.0, 12.0]:
    k, i, d, a = P.pci_sim(Wm, g)
    print(f"  g = {g:4.1f}   K = {k:.3f}   integración = {i:.2f}   diferenciación = {d:.2f}")

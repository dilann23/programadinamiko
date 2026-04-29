import heapq, math

# --- Nodo del árbol ---
class Nodo:
    def __init__(self, simbolo, freq):
        self.simbolo = simbolo
        self.freq = freq
        self.izq = self.der = None
    def __lt__(self, otro):
        return self.freq < otro.freq

# --- Construir árbol y obtener códigos ---
def huffman(frecuencias):
    heap = [Nodo(s, f) for s, f in frecuencias.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        n1 = heapq.heappop(heap)
        n2 = heapq.heappop(heap)
        padre = Nodo(None, n1.freq + n2.freq)
        padre.izq, padre.der = n1, n2
        print(f"  Combinar {n1.simbolo or '?'}({n1.freq}) + {n2.simbolo or '?'}({n2.freq}) → ({padre.freq})")
        heapq.heappush(heap, padre)

    # Recorrer árbol para obtener códigos
    codigos = {}
    def recorrer(nodo, codigo=""):
        if nodo is None: return
        if nodo.simbolo:
            codigos[nodo.simbolo] = codigo or "0"
        recorrer(nodo.izq, codigo + "0")
        recorrer(nodo.der, codigo + "1")

    recorrer(heap[0])
    return codigos


# --- Main ---
frecuencias = {'ERROR': 45, 'INFO': 120, 'WARN': 30, 'DEBUG': 80, 'TRACE': 15}
total = sum(frecuencias.values())

print("Construcción del árbol:")
codigos = huffman(frecuencias)

print(f"\n{'Palabra':>8} | {'Freq':>5} | {'Código':>6} | {'Bits total':>10}")
print("-" * 40)
bits_huffman = 0
for s, c in sorted(codigos.items(), key=lambda x: frecuencias[x[0]], reverse=True):
    bt = len(c) * frecuencias[s]
    bits_huffman += bt
    print(f"{s:>8} | {frecuencias[s]:>5} | {c:>6} | {bt:>10}")

bits_fijos = total * math.ceil(math.log2(len(frecuencias)))
print(f"\nSin compresión: {bits_fijos} bits")
print(f"Con Huffman:    {bits_huffman} bits")
print(f"Ahorro:         {(1 - bits_huffman/bits_fijos)*100:.1f}%")
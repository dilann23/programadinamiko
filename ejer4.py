v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"

m = len(v1)
n = len(v2)

# Crear tabla llena de ceros
dp = [[0] * (n + 1) for _ in range(m + 1)]

# Llenar la tabla
for i in range(1, m + 1):
    for j in range(1, n + 1):
        if v1[i-1] == v2[j-1]:          # si las letras son iguales
            dp[i][j] = dp[i-1][j-1] + 1
        else:                             # si son diferentes
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])

# Mostrar tabla
print("Tabla DP:")
print("    " + " ".join(f"{c:>2}" for c in " " + v2))
for i in range(m + 1):
    letra = " " if i == 0 else v1[i-1]
    print(f" {letra} " + " ".join(f"{dp[i][j]:>2}" for j in range(n + 1)))

# Reconstruir la subsecuencia (backtracking)
resultado = []
i, j = m, n
while i > 0 and j > 0:
    if v1[i-1] == v2[j-1]:
        resultado.append(v1[i-1])
        i -= 1
        j -= 1
    elif dp[i-1][j] > dp[i][j-1]:
        i -= 1
    else:
        j -= 1

resultado.reverse()
lcs = "".join(resultado)

print(f"\nv1: {v1}")
print(f"v2: {v2}")
print(f"LCS encontrada: {lcs}")
print(f"Longitud: {len(lcs)} caracteres en común")
print(f"\nSignificado: son las partes que NO cambiaron entre versiones")
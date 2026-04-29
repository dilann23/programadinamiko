# Proyectos: (nombre, ganancia, costo)
proyectos = [
    ("HealthTech", 7, 3),
    ("AI Startup", 9, 5),
    ("GreenTech",  4, 2),
    ("Fintech",    6, 4),
]

presupuesto = 10
n = len(proyectos)

# Crear tabla llena de ceros
dp = [[0] * (presupuesto + 1) for _ in range(n + 1)]

# Llenar la tabla
for i in range(1, n + 1):
    nombre, ganancia, costo = proyectos[i - 1]
    for dinero in range(presupuesto + 1):
        # Opción 1: no comprar este proyecto
        dp[i][dinero] = dp[i-1][dinero]
        # Opción 2: comprarlo si alcanza el dinero
        if costo <= dinero:
            con_proyecto = dp[i-1][dinero - costo] + ganancia
            if con_proyecto > dp[i][dinero]:
                dp[i][dinero] = con_proyecto

# Mostrar tabla
print("Tabla DP:")
for i in range(n + 1):
    nombre = "inicio" if i == 0 else proyectos[i-1][0]
    print(f"{nombre:>12}: {dp[i]}")

print(f"\nMejor ganancia posible: ${dp[n][presupuesto]}M")

# Ver cuáles proyectos se eligieron
print("\nProyectos elegidos:")
dinero = presupuesto
for i in range(n, 0, -1):
    if dp[i][dinero] != dp[i-1][dinero]:
        nombre, ganancia, costo = proyectos[i-1]
        print(f"  → {nombre} | gana ${ganancia}M | cuesta ${costo}M")
        dinero -= costo


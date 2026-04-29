def cajero_greedy(monto, denominaciones):
    denominaciones = sorted(denominaciones, reverse=True)
    restante = monto

    print(f"\nDispensando ${monto:,} COP")
    print(f"{'Billete':>10} | {'Cant':>5} | {'Restante':>10}")
    print("-" * 35)

    for billete in denominaciones:
        cantidad = restante // billete
        if cantidad > 0:
            restante -= billete * cantidad
            print(f"${billete:>9,} | {cantidad:>5} | ${restante:>9,}")

    print("-" * 35)
    if restante == 0:
        print("✓ Monto dispensado exactamente")
    else:
        print(f"✗ No se pudo cubrir: ${restante:,}")


# --- Caso original ---
cajero_greedy(87500, [50000, 20000, 10000, 5000, 1000])

# --- Con billete de $7,000 ---
cajero_greedy(87500, [50000, 20000, 10000, 7000, 5000, 1000])

# --- ¿Es óptimo con $7,000? Ejemplo crítico ---
print("\nEjemplo crítico con $14,000:")
cajero_greedy(14000, [50000, 20000, 10000, 7000, 5000, 1000])
print("Óptimo real: $7,000 x 2 = 2 billetes")
print("→ Greedy NO es óptimo con denominaciones arbitrarias")

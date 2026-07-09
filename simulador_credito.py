def calcular_tabla_amortizacion(monto, tasa_anual, plazo_meses):
    """
    Calcula la tabla de amortización usando el sistema Francés (cuotas fijas).
    """
    tasa_mensual = (tasa_anual / 100) / 12
    # Fórmula del sistema francés para cuota fija
    cuota_mensual = monto * (tasa_mensual * (1 + tasa_mensual)**plazo_meses) / ((1 + tasa_mensual)**plazo_meses - 1)
    
    tabla = []
    saldo_remanente = monto
    
    for mes in range(1, plazo_meses + 1):
        interes_mes = saldo_remanente * tasa_mensual
        capital_mes = cuota_mensual - interes_mes
        saldo_remanente -= capital_mes
        
        tabla.append({
            "Mes": mes,
            "Cuota": round(cuota_mensual, 2),
            "Interés": round(interes_mes, 2),
            "Abono Capital": round(capital_mes, 2),
            "Saldo": round(max(0, saldo_remanente), 2)
        })
    
    return cuota_mensual, tabla

def simular_credito():
    # Se eliminó os.system('cls') para evitar cierres inesperados en la terminal de VS Code
    print("\n" + "=" * 60)
    print("      SISTEMA DE SIMULACIÓN DE CRÉDITO Y ANÁLISIS DE RIESGO      ")
    print("=" * 60)
    
    # 1. CAPTURA DE DATOS DEL SOLICITANTE
    nombre = input("Nombre del solicitante: ")
    ingresos = float(input("Ingresos mensuales netos ($): "))
    monto_solicitado = float(input("Monto del crédito solicitado ($): "))
    plazo_meses = int(input("Plazo del crédito (en meses): "))
    
    # Variables de Perfil de Riesgo
    print("\n--- Perfil del Cliente ---")
    historial = input("Historial crediticio (Excelente / Regular / Malo): ").strip().capitalize()
    estabilidad = int(input("Antigüedad laboral (en meses): "))
    
    # 2. CONFIGURACIÓN DE TASA BASE Y AJUSTE POR RIESGO (Scoring)
    tasa_base = 12.0  # 12% anual base
    
    if historial == "Excelente":
        tasa_base -= 1.5
    elif historial == "Malo":
        tasa_base += 5.0
        
    if estabilidad < 12:
        tasa_base += 1.0
        
    print(f"\n[INFO] Tasa Activa Asignada según Perfil de Riesgo: {tasa_base}% Anual")
    
    # 3. CÁLCULO PRELIMINAR DE LA CUOTA
    cuota, tabla_desglose = calcular_tabla_amortizacion(monto_solicitado, tasa_base, plazo_meses)
    
    # 4. EVALUACIÓN DE RIESGO DE DEFAULT (Capacidad de Pago)
    relacion_ingreso_cuota = cuota / ingresos
    
    print("\n" + "=" * 60)
    print("                      DICTAMEN DE RIESGO                         ")
    print("=" * 60)
    print(f"Solicitante: {nombre}")
    print(f"Cuota mensual calculada: ${cuota:.2f}")
    print(f"Relación Cuota/Ingreso: {relacion_ingreso_cuota * 100:.1f}%")
    
    if relacion_ingreso_cuota > 0.40:
        print("\n❌ DICTAMEN: RECHAZADO POR RIESGO DE LIQUIDEZ")
        print("Motivo: La cuota mensual excede el umbral máximo permitido (40% de los ingresos).")
        return
    elif historial == "Malo":
        print("\n❌ DICTAMEN: RECHAZADO POR POLÍTICA DE RIESGO CREDITICIO")
        print("Motivo: El historial del cliente presenta un comportamiento de pago crítico.")
        return
    else:
        print("\n✅ DICTAMEN: CRÉDITO PRE-APROBADO")
    
    # 5. MOSTRAR TABLA DE AMORTIZACIÓN SI ES APROBADO
    ver_tabla = input("\n¿Desea visualizar la tabla de amortización completa? (S/N): ").strip().upper()
    if ver_tabla == "S":
        print("\n" + "-" * 65)
        print(f"{'MES':<6} | {'CUOTA':<12} | {'INTERÉS':<12} | {'ABONO CAP.':<12} | {'SALDO':<12}")
        print("-" * 65)
        for fila in tabla_desglose:
            print(f"{fila['Mes']:<6} | ${fila['Cuota']:<11} | ${fila['Interés']:<11} | ${fila['Abono Capital']:<11} | ${fila['Saldo']:<11}")
        print("-" * 65)

    # Pausa final para que la consola de Windows/PowerShell no se cierre sola
    input("\nPresiona Enter para salir...")

if __name__ == "__main__":
    simular_credito()
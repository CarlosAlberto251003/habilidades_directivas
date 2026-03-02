import pandas as pd
import os

def cargar_datos(file_path):
    if not os.path.exists(file_path):
        print(f"Error: No se encontró el archivo '{file_path}'")
        return None
    return pd.read_csv(file_path)

def realizar_calculos(df):
    MAX_NOTA = 10.0
    UMBRAL_REPROBADO = 6.0
    UMBRAL_RIESGO = 6.5
    
    df['reprobado'] = df['calificacion'] < UMBRAL_REPROBADO
    
    indice_reprobacion = (df.groupby('materia')['reprobado'].mean() * 100).sort_values(ascending=False)
    promedio_carrera_pct = (df.groupby('carrera')['calificacion'].mean() / MAX_NOTA * 100).sort_values(ascending=False)
    reprobados_pct_semestre = (df.groupby('semestre')['reprobado'].mean() * 100).sort_index()
    estudiantes_riesgo = df[df['calificacion'] < UMBRAL_RIESGO]
    pct_riesgo = (len(estudiantes_riesgo) / len(df)) * 100
    
    return indice_reprobacion, promedio_carrera_pct, reprobados_pct_semestre, pct_riesgo, len(df)

def pausar():
    """Mantiene la sección visible hasta que el usuario presione una tecla."""
    print("\n" + "."*40)
    input(" SECCIÓN FINALIZADA. Presione ENTER para volver al menú...")
    print("."*40)

def guardar_reporte(rep, prom, ten, riesgo, total):
    nombre_archivo = 'reporte_rendimiento.txt'
    with open(nombre_archivo, 'w', encoding='utf-8') as f:
        f.write("REPORTE DETALLADO DE RENDIMIENTO\n")
        f.write("="*33 + "\n")
        f.write(f"Materias críticas: {rep.index[0]} ({rep.values[0]:.2f}%)\n")
        f.write(f"Carrera líder: {prom.index[0]} ({prom.values[0]:.2f}%)\n")
        f.write(f"Riesgo institucional: {riesgo:.2f}%\n")
        f.write(f"Total registros: {total}\n")
    print(f"\n[SISTEMA] Reporte guardado como '{nombre_archivo}'")
    pausar()

def menu_principal():
    df = cargar_datos('datos_rendimiento_universidad.csv')
    if df is None: return

    rep, prom, ten, riesgo, total = realizar_calculos(df)

    while True:
        
        print("\n" + "="*40)
        print("   SISTEMA DE ANÁLISIS UNIVERSITARIO")
        print("="*40)
        print("1. Ver Materias (Índice de Reprobación)")
        print("2. Ver Carreras (Promedio de Efectividad)")
        print("3. Ver Tendencias (Reprobación por Semestre)")
        print("4. Ver Riesgos Académicos Globales")
        print("5. Guardar reporte en .txt")
        print("6. Salir")
        
        opcion = input("\nSeleccione una opción (1-6): ")

        if opcion == '1':
            print("\n--- ÍNDICE DE REPROBACIÓN POR MATERIA ---")
            for m, p in rep.items(): print(f"- {m}: {p:.2f}%")
            pausar()
        
        elif opcion == '2':
            print("\n--- EFECTIVIDAD POR CARRERA ---")
            for c, p in prom.items(): print(f"- {c}: {p:.2f}%")
            pausar()
            
        elif opcion == '3':
            print("\n--- REPROBACIÓN POR SEMESTRE ---")
            for s, p in ten.items(): print(f"  Semestre {s}: {p:.2f}%")
            pausar()
            
        elif opcion == '4':
            print("\n--- DETECCIÓN DE RIESGOS ---")
            print(f"Alumnos en riesgo crítico: {riesgo:.2f}%")
            print(f"Total de datos analizados: {total}")
            pausar()
            
        elif opcion == '5':
            guardar_reporte(rep, prom, ten, riesgo, total)
            
        elif opcion == '6':
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    menu_principal()
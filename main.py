import json
import calculator
import url_builder

def cargar_categorias():
    with open('categorias.json', 'r') as f:
        return json.load(f)

def run_chatbot():
    print("--- Bienvenido a la calculadora ML ---")
    categorias = cargar_categorias()

    # 1. Entrada de datos inicial
    ean = input("Por favor ingresa el EAN/UPC del producto: ").strip()
    
    # Validación Senior de entrada [cite: 131, 140]
    if not ean.isdigit() or len(ean) < 12:
        print("Error: El EAN debe ser un número de 12 o 13 dígitos.")
        return

    costo_propio = float(input("Ingresa tu costo de adquisición: "))

    # 2. Generar y mostrar URL de búsqueda [cite: 141, 153]
    url = url_builder.generar_url_busqueda(ean)
    print(f"\nEn este link encontrarás el precio más bajo encontrado:\n{url}")
    
    # 3. Captura de variables del mercado [cite: 154, 155]
    precio_competencia = float(input("\nIngresa el precio de la competencia: "))
    
    print("\nCategorías disponibles:")
    for i, cat in enumerate(categorias.keys(), 1):
        print(f"{i}. {categorias[cat]['nombre']}")
    
    opcion_cat = int(input("Selecciona el número de la categoría: "))
    cat_key = list(categorias.keys())[opcion_cat - 1]
    
    tipo_pub = input("¿Tipo de publicación? (C)lásica o (P)remium: ").upper()
    comision_pct = categorias[cat_key]['comision_clasica'] if tipo_pub == 'C' else categorias[cat_key]['comision_premium']

    # 4. Cálculo de utilidad final [cite: 126, 193]
    utilidad = calculator.calcular_utilidad(precio_competencia, costo_propio, comision_pct)
    
    print(f"\n--- Resultados para el producto ---")
    print(f"Utilidad estimada: ${utilidad}")
    
    if utilidad < 0:
        print("¡Ojo! Con ese precio de competencia estarías perdiendo dinero.")
    
    continuar = input("\n¿Deseas calcular otro producto? (S/N): ").upper()
    if continuar == 'S':
        run_chatbot()
    else:
        print("Gracias por usar la calculadora ML. ¡Vuelve pronto! 😊")

if __name__ == "__main__":
    run_chatbot()
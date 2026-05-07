def calcular_utilidad(precio_venta, costo_producto, comision_porcentaje, costo_fijo_base=30):
    """
    Calcula la utilidad neta restando comisiones y costos fijos de Mercado Libre.
    """
    # 1. Calculamos la comisión por el porcentaje de la categoría
    comision_variable = precio_venta * comision_porcentaje
    
    # 2. Regla Senior: Si el producto cuesta menos de $299, se cobra costo fijo [cite: 206, 296]
    # Si cuesta $299 o más, el costo fijo es $0 [cite: 297]
    cargo_extra = costo_fijo_base if precio_venta < 299 else 0
    
    # 3. Cálculo final: Precio - Costo - Comisión - Cargo Extra
    utilidad_neta = precio_venta - costo_producto - comision_variable - cargo_extra
    
    return round(utilidad_neta, 2)
def generar_url_busqueda(ean):
    """
    Construye la URL de búsqueda de Mercado Libre México usando el código universal (EAN/UPC).
    """
    # Limpiamos el código por si el usuario metió espacios por error [cite: 140]
    codigo_limpio = str(ean).strip()
    
    # URL base para el buscador de Mercado Libre México [cite: 104]
    url_base = "https://listado.mercadolibre.com.mx/"
    
    # Retornamos la URL estructurada [cite: 141]
    return f"{url_base}{codigo_limpio}#D[A:{codigo_limpio}]"
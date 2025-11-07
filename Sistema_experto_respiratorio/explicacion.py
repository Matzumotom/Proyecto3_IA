def generar_explicacion(resultado: dict, trazas: dict) -> dict:
    """
    Genera una explicacion legible de los diagnosticos y las reglas que se aplicaron.
    
    Args:
        resultado: dict de diagnosticos con su certeza {diagnostico: certeza}
        trazas: dict con detalle de reglas aplicadas {diagnostico: [ {regla, certeza, explicacion}, ... ]}

    Returns:
        dict con formato:
        {
            diagnostico: {
                'texto': resumen del diagnostico y certeza,
                'detalles': lista de detalles por regla aplicada
            }
        }
    """
    salida = {}
    for diag, cf in resultado.items():
        # Para cada diagnostico, se construye una lista con detalle de cada regla que contribuyo
        detalles = [
            f"{t['regla']} (certeza {t['certeza']}) -> {t['explicacion']}"
            for t in trazas.get(diag, [])
        ]
        # Resume el diagnostico y su certeza
        texto = f"Diagnostico sugerido: {diag}. Certeza: {round(cf*100,1)}%."
        salida[diag] = {'texto': texto, 'detalles': detalles}
    return salida

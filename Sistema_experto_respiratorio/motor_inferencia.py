import yaml
from collections import defaultdict

def combinar_certeza(c1: float, c2: float) -> float:
    """
    Combina dos valores de certeza tipo MYCIN simplificado.
    CF_combinada = c1 + c2 * (1 - c1)
    Ambos valores deben estar en el rango [0,1]
    """
    return c1 + c2 * (1 - c1)

class MotorInferencia:
    def __init__(self, archivo_reglas: str = 'base_conocimiento.yml'):
        """
        Inicializa el motor de inferencia cargando las reglas desde un archivo YAML.
        archivo_reglas: ruta del archivo de reglas en formato YAML
        """
        with open(archivo_reglas, 'r', encoding='utf-8') as f:
            contenido = yaml.safe_load(f)
        # Se guardan las reglas del sistema experto
        self.reglas = contenido.get('reglas', [])

    def regla_coincide(self, regla: dict, hechos: dict) -> bool:
        """
        Comprueba si todas las condiciones 'si' de la regla estan
        satisfechas por los hechos proporcionados.
        Retorna True si la regla coincide, False en caso contrario.
        """
        for condicion in regla.get('si', []):
            for clave, valor in condicion.items():
                if clave not in hechos:
                    return False  # Si falta un hecho, la regla no aplica
                if hechos[clave] != valor:
                    return False  # Si el valor no coincide, la regla no aplica
        return True

    def encadenamiento_adelante(self, hechos: dict):
        """
        Aplica todas las reglas sobre los hechos y devuelve:
        - combinados: dict {diagnostico: cf_combinado}
        - trazas: dict {diagnostico: [ {regla, certeza, explicacion}, ... ] }
        """
        hallazgos = defaultdict(list)

        # Recorre todas las reglas y verifica si coinciden
        for regla in self.reglas:
            if self.regla_coincide(regla, hechos):
                diag = regla['entonces']['diagnostico']
                cf = float(regla['entonces']['certeza'])
                hallazgos[diag].append((regla['id'], cf, regla['entonces'].get('explicacion', '')))

        combinados = {}  # Almacena la certeza combinada de cada diagnostico
        trazas = {}      # Almacena la trazabilidad de que reglas contribuyeron

        for diag, lista in hallazgos.items():
            cf_total = 0.0
            detalle = []
            for (rid, cf, exp) in lista:
                cf_total = combinar_certeza(cf_total, cf)  # Combina certezas
                detalle.append({'regla': rid, 'certeza': cf, 'explicacion': exp})
            combinados[diag] = cf_total
            trazas[diag] = detalle

        return combinados, trazas

    def diagnosticar(self, hechos: dict):
        """
        Devuelve el diagnostico mas probable junto con su certeza
        usando el encadenamiento hacia adelante.
        """
        resultados, trazas = self.encadenamiento_adelante(hechos)
        if not resultados:
            return "No se encontro un diagnostico con las reglas actuales."
        # Selecciona el diagnostico con mayor certeza
        diag_principal = max(resultados.items(), key=lambda x: x[1])
        diag, certeza = diag_principal
        return f"{diag} ({round(certeza * 100, 1)}% de certeza)"

    def reglas_para(self, diagnostico: str):
        """
        Devuelve todas las reglas cuyo diagnostico final coincide
        con el parametro 'diagnostico'.
        """
        salida = []
        for regla in self.reglas:
            if regla['entonces']['diagnostico'] == diagnostico:
                salida.append(regla)
        return salida

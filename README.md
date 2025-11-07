# Proyecto3_IA

# Sistema Experto Respiratorio

Este proyecto es un Sistema Experto para ayudar en el diagnostico de enfermedades respiratorias usando reglas medicas.

## Caracteristicas principales

* **Interfaz de usuario**: formulario con Streamlit para ingresar edad, sexo, sintomas, factores de riesgo y evolucion.
* **Motor de inferencia**: clase `MotorInferencia` que aplica reglas sobre los sintomas y factores de riesgo.
* **Base de conocimientos**: archivo `base_conocimiento.yml` con reglas de enfermedades como asma, bronquitis, neumonia, EPOC y COVID-19.
* **Explicaciones**: muestra como cada regla contribuyo al diagnostico y la certeza estimada.
* **Certeza**: cada diagnostico tiene un factor de certeza que se combina cuando varias reglas aplican.

## Uso

1. Se necesitan instalar dependencias, copie y pegue esto en la terminal:

```bash
pip install streamlit pyyaml
```

2. Para ejecutar la aplicacion copie lo siguiente:

```bash
Primero:
cd /workspaces/Proyecto3_IA/Sistema_experto_respiratorio

Luego:
streamlit run app.py
```


## Archivos principales

* `app.py`: interfaz en Streamlit
* `motor_inferencia.py`: motor de reglas y razonamiento
* `explicacion.py`: generacion de explicaciones de diagnosticos
* `base_conocimiento.yml`: reglas y base de conocimientos

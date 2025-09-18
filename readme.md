# BotPymes: Chatbot Bilingüe con Procesamiento de Lenguaje Natural para PYMEs

## Descripción

BotPymes es un proyecto innovador de procesamiento de lenguaje natural (PLN) para asistir a pequeñas y medianas empresas (PYMEs) en la gestión de interacciones con clientes. Desarrollado inicialmente para la agencia de turismo DeAventura, este chatbot bilingüe (español e inglés) responde a consultas sobre reservas, recomendaciones, promociones y emergencias. Su diseño escalable permite adaptarlo a cualquier sector, ofreciendo una solución accesible y de bajo costo para PYMEs con recursos limitados.

El proyecto incluye entrenamiento con una red neuronal, visualización de datos y documentación detallada. Es evidencia de entrega para el bootcamp Talento Tech el 17/09/2025.

---

## Tecnologías Utilizadas

**Lenguaje:** Python 3.13.7

**Librerías:**
- `spacy`: lematización y procesamiento de texto bilingüe
- `keras`: construcción y entrenamiento del modelo de red neuronal
- `scikit-learn`: métricas de evaluación (precisión, matriz de confusión)
- `numpy`: operaciones con matrices y vectores
- `matplotlib` y `seaborn`: visualización de datos
- `wordcloud`: generación de nubes de palabras
- `nltk`: tokenización básica y detección de idioma
- `pickle`: serialización de datos
- `json`: estructuración de intents y responses

**Herramientas:**
- Visual Studio Code (VSCode)
- Jupyter Notebook
- Google Collab
- Git y GitHub

---

## Instrucciones de Instalación

1. **Clona el repositorio:**
    ```bash
    git clone https://github.com/tu-usuario/Bot_Pymes.git
    cd Bot_Pymes
    ```

2. **Crea un entorno virtual (recomendado):**
    - Windows:
      ```bash
      python -m venv venv
      venv\Scripts\activate
      ```
    - Mac/Linux:
      ```bash
      python3 -m venv venv
      source venv/bin/activate
      ```

3. **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
    > El archivo `requirements.txt` debe incluir: spacy, keras, scikit-learn, numpy, matplotlib, seaborn, wordcloud, nltk.

4. **Descarga modelos de idioma para SpaCy:**
    ```bash
    python -m spacy download es_core_news_sm
    python -m spacy download en_core_web_sm
    ```

5. **Verifica el entorno:**
    - Asegúrate de que el kernel de Jupyter o el intérprete de Python en VSCode apunte a tu entorno virtual.

---

## Uso del Chatbot

### Entrenamiento del Modelo

- Actualiza el archivo `intents.json` con patrones y respuestas.
- Ejecuta el script de entrenamiento:
  ```bash
  python training.py
  ```
- Se generarán los archivos `words.pkl`, `classes.pkl` y `chatbot_model.keras`.

### Ejecución del Chatbot

- Inicia el chatbot:
  ```bash
  python Chatbot.py
  ```
- Ejemplos de interacción:
  - Español: `¿Qué recomendaciones tienes?`, `¿Tienen tours a cascadas?`
  - Inglés: `What about Medellín?`, `Do you have waterfall tours?`

El chatbot responderá según el intent detectado, seleccionando una respuesta aleatoria.

### Generación de Reportes

- Ejecuta el script de análisis:
  ```bash
  python Reports.py
  ```
- O usa el notebook `reports.ipynb` para visualizaciones interactivas (distribución de patterns, matriz de confusión). Los gráficos se guardarán o mostrarán según la configuración.

---

## Notas

- El chatbot soporta español e inglés con detección automática.
- Usa `training.ipynb` para pruebas y ajustes del modelo.
- Los archivos `.pkl` y `.keras` son esenciales para la predicción.

---

## Contribución

¡Contribuciones son bienvenidas!

1. Haz un fork del repositorio.
2. Crea una rama:
    ```bash
    git checkout -b feature/nueva-funcion
    ```
3. Realiza tus cambios y haz commit:
    ```bash
    git commit -m "Descripción del cambio"
    ```
4. Envía un pull request.

**Sugerencias de mejora:** Añadir más intents, integrar voz, optimizar el modelo para otros sectores.

---

## Contacto

- **Creador:** Sergio Muriel
- **Email:** murielgs7.doc@gmail.com
- **GitHub:** [SrMuriel](https://github.com/SrMuriel)

---

## Entrega

Este repositorio contiene la versión completa del proyecto BotPymes entregada el 17/09/2025 para evaluación en el bootcamp Talento Tech. Incluye código fuente, modelo entrenado, datos y documentación. Para acceso, los evaluadores deben ser invitados como colaboradores en GitHub.

---

## Agradecimientos

Gracias a Talento Tech y MINTIC Colombia por el soporte durante el desarrollo de este proyecto.
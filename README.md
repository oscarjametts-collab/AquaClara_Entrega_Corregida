# AquaClara - Entrega corregida

AquaClara es un MVP funcional de un asistente conversacional especializado en consumo hídrico residencial.

## Qué incluye esta versión

- Inicio con datos iniciales del hogar: número de personas, tipo de vivienda, comuna y origen del dato en m³.
- Caso piloto con Quilicura como ubicación por defecto, editable si se requiere.
- Validación del origen del consumo en m³: boleta individual, gastos comunes, remarcador, prorrateo, estimación o desconocido.
- Diagnóstico de consumo mensual en m³/persona/mes.
- Chat AquaClara con preguntas rápidas de hábitos:
  - duración promedio de duchas,
  - frecuencia mensual de lavadora,
  - forma de lavar la loza.
- Plan de ahorro de 30 días personalizado según diagnóstico y hábitos.
- Modo demo sin API key y modo IA conectada con OpenAI.
- Logo e identidad visual AquaClara.

## Archivos principales

```text
AquaClara_Entrega_Corregida/
├── app.py
├── knowledge_base.txt
├── requirements.txt
├── .env.example
├── setup_windows.bat
├── run_aquaclara_windows.bat
├── README.md
├── Instrucciones_AquaClara_Corregida.docx
└── assets/
    └── logo_aquaclara.jpeg
```

## Ejecución rápida en Windows

1. Descomprimir el ZIP.
2. Entrar a la carpeta `AquaClara_Entrega_Corregida`.
3. Hacer doble clic en `setup_windows.bat`.
4. Luego hacer doble clic en `run_aquaclara_windows.bat`.
5. La app se abrirá en el navegador.

## Ejecución manual

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Uso con API de OpenAI

1. Copiar `.env.example` como `.env`.
2. Abrir `.env` y pegar la API key real:

```text
OPENAI_API_KEY=tu_api_key_aqui
OPENAI_MODEL=gpt-4o-mini
```

Si no se configura API key, AquaClara funciona en modo demo local.

## Demo sugerida

1. Inicio:
   - Personas: 4
   - Tipo de vivienda: Departamento
   - Ubicación: Quilicura
   - Origen m³: Gastos comunes / liquidación de administración

2. Diagnóstico:
   - Consumo mensual: 28 m³
   - Resultado esperado: consumo alto, 7 m³/persona/mes

3. Chat:
   - Duchas: 12 minutos
   - Lavadora: 18 veces al mes
   - Loza: agua corriendo
   - Pregunta: “Con mi diagnóstico y hábitos, crea un plan de acción simple para reducir consumo este mes.”

4. Plan de ahorro:
   - Mostrar el plan personalizado de 30 días.

## Nota de alcance

El diagnóstico es referencial y educativo. En departamentos, si el dato viene de prorrateo o estimación, AquaClara advierte que la precisión es menor y recomienda validar con boleta, remarcador o administración.

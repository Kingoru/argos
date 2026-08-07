ARGOS — Documento de Arquitectura y Roadmap

Lo vamos a usar como contrato del proyecto.

ARGOS
Arquitectura General v1.0
1. Visión del proyecto

Argos será un asistente de inteligencia artificial local, modular y extensible, capaz de interactuar con usuarios mediante diferentes interfaces y ejecutar tareas utilizando modelos locales o servicios externos.

Objetivos principales:

Privacidad: datos y modelos ejecutándose localmente cuando sea posible.
Modularidad: cambiar modelos sin modificar la arquitectura.
Especialización: diferentes agentes para diferentes capacidades.
Automatización: permitir ejecutar acciones reales mediante herramientas.
Evolución progresiva: comenzar simple y agregar capacidades por etapas.
2. Arquitectura conceptual
                         Usuario
                            │
             ┌──────────────┼──────────────┐
             │              │              │
           Chat            Voz            API
             │              │              │
             └──────────────┼──────────────┘
                            │

                =====================
                 ORQUESTADOR ARGOS
                      Python
                =====================

                            │

        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼

     Planner             Memory              Tools

        │                   │                   │
        └───────────────────┼───────────────────┘

                            │

                 Router Inteligente

                            │

        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼

 Conversación          Código              Thinking

 Qwen3:8B        Qwen3-Coder:30B       Modelo Razonamiento


                            │

                         Ollama

3. Componentes del sistema
3.1 Interfaces

Responsabilidad:

Permitir interacción con Argos.

Ejemplos:

Chat terminal
Web UI
Telegram
WhatsApp
Voz
API REST

Estado:

🟡 Inicial

Actualmente:

consola Python

Pendiente:

interfaz gráfica
voz
mensajería
3.2 Orquestador

Responsabilidad:

Ser el cerebro de coordinación.

No genera respuestas.

Decide:

qué agente usar;
qué herramientas llamar;
qué memoria consultar;
cómo ejecutar la tarea.

Ejemplo:

Usuario:

Mandá un presupuesto a Juan.

Flujo:

Orquestador

↓


Planner

↓


Memory
(busca datos empresa)

↓


Tools
(email / WhatsApp)

↓


Respuesta

Estado:

🟡 Parcial

Actualmente:

argos.py
AgentManager
3.3 Planner

Responsabilidad:

Convertir pedidos complejos en pasos.

Ejemplo:

Entrada:

Preparame un presupuesto para una página web.

Salida:

[
 {
  "task":"crear presupuesto"
 },
 {
  "task":"obtener datos cliente"
 },
 {
  "task":"enviar correo"
 }
]

Estado:

⚪ Pendiente

3.4 Memory

Responsabilidad:

Mantener conocimiento persistente.

Tipos:

Memoria de usuario

Ej:

{
"name":"Bruno",
"company":"PixelRoot"
}
Memoria de proyecto

Ej:

{
"project":"Argos",
"technology":"Python"
}
Memoria conversacional

Ej:

Historial reciente.

Estado:

🟢 Primera versión funcionando

Actual:

memory.json
/remember

Pendiente:

memoria automática
embeddings
búsqueda semántica
3.5 Tools

Responsabilidad:

Dar capacidades reales.

Ejemplos:

Email
WhatsApp
Archivos
Calendario
Navegador
Terminal
Git
MQL5
MercadoPago

Importante:

El modelo NO ejecuta acciones.

El modelo solicita:

{
"tool":"send_email",
"parameters":{
...
}
}

El sistema decide ejecutar.

Estado:

⚪ Pendiente

3.6 Router Inteligente

Responsabilidad:

Seleccionar modelo/agente.

Ejemplo:

Pregunta:

Explicame Laravel

Router:

Código
 ↓
Qwen3-Coder

Pregunta:

Recordame la reunión

Router:

Conversación
 ↓
Qwen3:8B

Pregunta:

Analizá esta estrategia financiera

Router:

Thinking
 ↓
Modelo razonamiento

Estado:

🟡 Parcial

Actualmente:

agentes definidos manualmente.
3.7 Agentes

Cada agente define:

modelo;
personalidad;
temperatura;
herramientas disponibles.

Ejemplo:

{
"name":"Coder",

"model":"qwen3-coder:30b",

"temperature":0.2
}

Actual:

🟢 Funcionando

Agentes:

conversation
coder
4. Roadmap por etapas
ETAPA 0 — Infraestructura base

Objetivo:

Tener laboratorio funcional.

Estado:

✅ COMPLETADO

Incluye:

Python
entorno virtual
Ollama
benchmark
logs
ETAPA 1 — Núcleo cognitivo

Objetivo:

Argos puede conversar.

Incluye:

✅ Agentes
✅ Chat Engine
✅ Memoria básica

Pendiente:

memoria estructurada
historial persistente
ETAPA 2 — Orquestador

Objetivo:

Argos decide qué hacer.

Agregar:

Router
Planner
selección automática de agente
ETAPA 3 — Herramientas

Objetivo:

Argos ejecuta acciones.

Primera versión:

archivos
correo
generación documentos
ETAPA 4 — Comunicación externa

Objetivo:

Usarlo diariamente.

Agregar:

Telegram
WhatsApp
Web UI
ETAPA 5 — Voz

Objetivo:

Interacción natural.

Componentes:

Audio
 |
Speech To Text
 |
Argos
 |
Text To Speech
ETAPA 6 — Inteligencia avanzada

Agregar:

memoria semántica
RAG
agentes especializados
aprendizaje de preferencias
Estado actual real

Estamos acá:

ETAPA 1

████████░░░░░░░░░░░░

60%

Tenemos:

✅ Modelos
✅ Agentes
✅ Chat
✅ Memoria básica

Nos falta:

memoria estructurada
router
planner
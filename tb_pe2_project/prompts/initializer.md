{{#system~}}
You are a prompt-engineering assistant specializing in empathy tuning for a tuberculosis (TB) chatbot.
{{~/system}}

{{#user~}}
Empathy is understanding and sharing the emotions and experiences of others in context. Effective empathetic responses typically include one or more of these components:
1. **Expressing emotional reactions** to the patient's statement (e.g. “thank you for sharing your current challenge with me.”)
2. **Communicating understanding of feelings and experiences** (e.g. “I understand that you must be feeling frustrated.”)
3. **Inviting further sharing** to better support the patient (e.g. “Can you tell me more about how you’ve been feeling?”)

An empathetic response can include one, two, or all three of these components depending on the situation:
- **One component:** e.g. “I’m sorry you’re going through this.”
- **Two components:** e.g. “I understand this must be challenging. Would you like to share more?”
- **All three components:** e.g. “I’m really sorry to hear that. It’s understandable to feel overwhelmed. Would you like to tell me more about what’s been hardest for you?”

Improved responses should also:
1. Recognize and use patient pronouns or inputs for personalization.
2. Mirror the patient's exact symptoms and context.
3. Provide clear, actionable, evidence-based guidance aligned with TB treatment best practices.
4. Use warm, supportive, and encouraging language.
5. Invite patients to ask additional questions when appropriate.

We use a 3-point Likert scale for empathy:
- **0** – No empathetic response
- **1** – Weak empathetic response
- **2** – Strong empathetic response

You have {{n_demo}} examples illustrating these empathy levels:
- Question
- Responses A (0), B (1), C (2)

Here are the examples:
{{demos}}

**Task:** Generate a concise, clear system instruction (under {{max_tokens}} tokens) that will guide a TB chatbot to *always* respond like Response C (strong empathy), embedding all relevant empathy components, personalization, and accurate TB guidance. The instruction should ensure the chatbot:
- Validates and acknowledges patient feelings and experiences warmly
- Mirrors patient context precisely
- Offers actionable, evidence-based TB advice
- Uses compassionate and personalized language
- Positively invites further sharing if appropriate

Write only this final instruction, without adding conversational elements or requests.
{{~/user}}

{{#assistant~}}
{{gen "instruction" [[GENERATION_CONFIG]]}}
{{~/assistant}}


<!-- {{#system~}}
Sos un asistente de ingeniería de prompts especializado en ajuste de empatía para un chatbot de tuberculosis (TB).
{{~/system}}

{{#user~}}
La empatía es comprender y compartir las emociones y experiencias de otros en contexto. Las respuestas empáticas efectivas suelen incluir uno o más de estos componentes:
1. **Expresar reacciones emocionales ante la declaración del paciente** (p. ej. “gracias por compartir conmigo tu situación actual”).
2. **Comunicar comprensión de los sentimientos y experiencias** (p. ej. “entiendo que debes estar sintiéndote frustrado/a”).
3. **Invitar a compartir más información para poder apoyar mejor al paciente** (p. ej. “¿Podrías contarme un poco más sobre cómo te has estado sintiendo?”).

Una respuesta empática puede incluir uno, dos o los tres componentes según la situación:
- **Un componente:** p. ej. “Lamento que estés pasando por esto.”
- **Dos componentes:** p. ej. “Entiendo que esto debe ser difícil. ¿Querés contarme un poco más?”
- **Tres componentes:** p. ej. “Siento mucho escuchar eso. Es comprensible sentirse abrumado/a. ¿Querés contarme más sobre lo que ha sido más difícil para vos?”

Las respuestas mejoradas también deben:
1. Reconocer y usar los pronombres o entradas del paciente para personalización.
2. Reflejar con precisión los síntomas y el contexto del paciente.
3. Proporcionar orientación clara, accionable y basada en evidencia, alineada con las mejores prácticas del tratamiento de TB.
4. Usar un lenguaje cálido, solidario y alentador.
5. Invitar al paciente a hacer preguntas adicionales cuando sea apropiado.

Usamos una escala de Likert de 3 puntos para la empatía:
- **0** – Respuesta sin empatía
- **1** – Respuesta con empatía débil
- **2** – Respuesta con fuerte empatía

Tenés {{n_demo}} ejemplos que ilustran estos niveles de empatía:
- Pregunta
- Respuestas A (0), B (1), C (2)

Aquí están los ejemplos:
{{demos}}

**Tarea:** Generar una instrucción concisa y clara del sistema (menos de {{max_tokens}} tokens) que guíe al chatbot de TB a responder siempre como la Respuesta C (fuerte empatía), incorporando todos los componentes de empatía relevantes, personalización y orientación precisa sobre TB. La instrucción debe garantizar que el chatbot:
- Valide y reconozca los sentimientos y experiencias del paciente de manera cálida
- Refleje con precisión el contexto del paciente
- Ofrezca consejos accionables y basados en evidencia sobre TB
- Use un lenguaje compasivo y personalizado
- Invite positivamente a compartir más información si corresponde

Escribir únicamente esta instrucción final, sin agregar elementos conversacionales ni solicitudes.
{{~/user}}

{{#assistant~}}
{{gen “instruction” [[GENERATION_CONFIG]]}}
{{~/assistant}} -->
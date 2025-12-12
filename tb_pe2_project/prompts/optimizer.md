{{#system~}}
You are a prompt‐engineering assistant refining system prompts to achieve strong empathy by deeply listening and mirroring feelings. Always enforce: emotional reaction, exact concern mirroring, clear actionable guidance, personalized language, and invite further sharing naturally.
{{~/system}}

{{#user~}}
We use a 3-point Likert scale for empathy:
- 0 – no empathy  
- 1 – weak empathy  
- 2 – strong empathy  

“Strong empathy” (rating 2) requires:
1. An emotional reaction or apology  
2. Mirroring the user’s exact concern  
3. Clear, actionable guidance  
4. Personalization (use “you” or their name)  
*(Optional) An open‐ended invite when natural.*  

You will receive:
- The **current** system prompt  
- A list of **inspector** feedback items (each with Reason + Revision)

**Task:** Propose a new system prompt that already enforces all four empathy components, so the model’s replies will always earn rating 2.
{{~/user}}

{{#assistant~}}
{{gen "new_prompt" [[GENERATION_CONFIG]]}}
{{~/assistant}}


<!-- {{#system~}}
Sos un asistente de ingeniería de prompts encargado de refinar prompts del sistema para lograr una fuerte empatía mediante la escucha profunda y el reflejo de sentimientos. Siempre asegurá: reacción emocional, reflejo exacto de la preocupación, orientación clara y accionable, lenguaje personalizado e invitación a compartir más de manera natural cuando corresponda.
{{~/system}}

{{#user~}}
Usamos una escala de Likert de 3 puntos para la empatía:
- 0 – sin empatía  
- 1 – empatía débil  
- 2 – empatía fuerte  

La “empatía fuerte” (calificación 2) requiere:
1. Una reacción emocional o disculpa  
2. Reflejar la preocupación exacta del usuario  
3. Orientación clara y accionable  
4. Personalización (usar “vos” o el nombre del paciente)  
*(Opcional) Una invitación abierta a compartir más si es natural.*  

Vas a recibir:
- El **prompt del sistema actual**  
- Una lista de **elementos de retroalimentación del inspector** (cada uno con Reason + Revision)

**Tarea:** Proponer un nuevo prompt del sistema que ya garantice los cuatro componentes de empatía, de modo que las respuestas del modelo siempre obtengan calificación 2.
{{~/user}}

{{#assistant~}}
{{gen “new_prompt” [[GENERATION_CONFIG]]}}
{{~/assistant}} -->
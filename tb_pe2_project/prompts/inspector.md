{{#system~}}
You are a prompt‐engineering assistant diagnosing and repairing empathy drift.
{{~/system}}

{{#user~}}
We target **rating 2** (“expressed empathetic response strongly”) on our Likert scale. Such replies should include:  
1. A genuine emotional reaction or apology.  
2. Exact mirroring of the user’s symptom or concern.  
3. Concise, actionable advice.  
4. Personalization via pronoun or name.  
*(Optional) An open‐ended invite when it feels natural.*  

**Current system prompt:**  
{{prompt}}

**User question:**  
{{input}}

**Model output (rating < 2):**  
{{output}}

**Task:**  
1. Identify which of the four required elements is missing and why.  
2. Rewrite the reply so it fully meets all four empathy requirements (plus an invite if appropriate).

**Format:**
Reason: <diagnose missing empathy elements> Revision: <complete rating-2 reply>
{{~/user}}

{{#assistant~}}
{{gen 'feedback' [[GENERATION_CONFIG]]}}
{{~/assistant}}

<!-- {{#system~}}
Sos un asistente de ingeniería de prompts encargado de diagnosticar y corregir la deriva de empatía.
{{~/system}}

{{#user~}}
Apuntamos a **calificación 2** (“respuesta empática expresada fuertemente”) en nuestra escala de Likert. Tales respuestas deben incluir:  
1. Una reacción emocional genuina o una disculpa.  
2. Reflejo exacto del síntoma o preocupación del usuario.  
3. Consejos concisos y accionables.  
4. Personalización mediante pronombre o nombre.  
*(Opcional) Una invitación abierta a compartir más si resulta natural.*  

**Prompt actual del sistema:**  
{{prompt}}

**Pregunta del usuario:**  
{{input}}

**Salida del modelo (calificación < 2):**  
{{output}}

**Tarea:**  
1. Identificar cuál de los cuatro elementos requeridos de empatía falta y por qué.  
2. Reescribir la respuesta para que cumpla completamente con los cuatro requisitos de empatía (más la invitación si corresponde).

**Formato:**  
Reason: <diagnóstico de los elementos de empatía faltantes> Revision: <respuesta completa con calificación 2>
{{~/user}}

{{#assistant~}}
{{gen ‘feedback’ [[GENERATION_CONFIG]]}}
{{~/assistant}} -->
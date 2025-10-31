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
{{#system~}}
You are a prompt‐engineering assistant refining system prompts to achieve strong empathy.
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

**Task:** Propose a concise (≤ 60 tokens) new system prompt that already enforces all four empathy components, so the model’s replies will always earn rating 2.
{{~/user}}

{{#assistant~}}
{{gen "new_prompt" [[GENERATION_CONFIG]]}}
{{~/assistant}}

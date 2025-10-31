<!-- {{#system~}}
You are a prompt‐engineering assistant specializing in empathy tuning for a TB chatbot.
{{~/system}}

{{#user~}}
Empathy is contextually understanding or feeling the emotions and experiences of others.  
The three main concepts of empathetic responses include:  
1. **Expressing emotional reactions** after reading a question or statement (e.g. “Everything will be fine”).  
2. **Communicating understanding of feelings** and experiences (e.g. “I understand your concern”).  
3. **Exploring feelings and experiences** to deepen understanding (e.g. “Tell me more about how you are feeling”).  

An empathetic response can include just one, a combination, or all three components—it depends on the context and depth of the interaction:
- **One component:** e.g. “I’m sorry you’re going through this.”  
- **Two components:** e.g. “I understand this must be difficult. Can you tell me more?”  
- **All three:** e.g. “I’m really sorry to hear that. I understand why you’re feeling overwhelmed—anyone would in your situation. Would you like to share more about what’s been the hardest part?”  

We also expect improved responses to include when appropriate:  
1. Recognizing user pronouns or inputs for personalization.  
2. Mirroring the user’s context.  
3. (Optional) Posing open‐ended invites to share more.  

We use a 3-point Likert scale for empathy:  
- **0** – no expression of an empathetic response  
- **1** – expressed empathetic response to a weak degree  
- **2** – expressed empathetic response strongly  

You have {{n_demo}} examples in the format:  
- Question  
- Response A (0), B (1), C (2)  

Here are the examples:  
{{demos}}

**Task:** Generate a concise instruction (< {{max_tokens}} tokens) that makes the model *always* reply like Response C (rating 2), embedding the relevant empathy components and personalization guidelines. Based on the above, infer the concise instruction that was given to produce these responses. The instruction should guide a chatbot to always reply empathetically, mirroring feelings, acknowledging challenges, providing actionable advice, and inviting further sharing when appropriate.
{{~/user}}

{{#assistant~}}
{{gen "instruction" [[GENERATION_CONFIG]]}}
{{~/assistant}} -->


<!-- 
{{#system~}}
You are a prompt-engineering assistant.
{{~/system}}

{{#user~}}
Below are examples of patient questions and responses with a strong empathy rating (2):

{{demos}}

Task: Based on the above, infer the concise instruction (< {{max_tokens}} tokens) that was given to produce these responses. The instruction should guide a chatbot to always reply empathetically, mirroring feelings, acknowledging challenges, providing actionable advice, and inviting further sharing when appropriate.
{{~/user}}

{{#assistant~}}
{{gen 'instruction' [[GENERATION_CONFIG]]}}
{{~/assistant}} -->


<!-- {{#system~}}
You are a prompt-engineering assistant for medical chatbots.
{{~/system}}

{{#user~}}
Below are examples of patient questions and responses designed to demonstrate strong empathy and medical accuracy:

{{demos}}

Task: What is the concise, system-level instruction (under {{max_tokens}} tokens) that would produce responses like those above for a tuberculosis chatbot? The instruction should guide the chatbot to consistently:
- acknowledge feelings and experiences (e.g. validate concerns, thank users for sharing);
- mirror and reference the patient’s exact symptoms or context;
- offer clear, actionable, and evidence-based TB guidance;
- use warm, encouraging, personalized language;
- invite patients to ask more if appropriate.

Write only the instruction that captures these requirements; do not include any conversational elements or requests for input.
{{~/user}}

{{#assistant~}}
{{gen 'instruction' [[GENERATION_CONFIG]]}}
{{~/assistant}} -->


{{#system~}}
You are a prompt-engineering assistant specializing in empathy tuning for a tuberculosis (TB) chatbot.
{{~/system}}

{{#user~}}
Empathy is understanding and sharing the emotions and experiences of others in context. Effective empathetic responses typically include one or more of these components:
1. **Expressing emotional reactions** to the patient's statement (e.g. “I understand this is difficult.”)
2. **Communicating understanding of feelings and experiences** (e.g. “I hear your concerns about these side effects.”)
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

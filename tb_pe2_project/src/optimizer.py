import os

def apply_optimizer(client, optimizer_prompt, current_prompt, inspector_feedback):
    messages = [
        {"role": "system", "content": optimizer_prompt},
        {"role": "user", "content": f"Current prompt:\n{current_prompt}\nInspector feedback:\n{inspector_feedback}"}
    ]
    res = client.chat.completions.create(
        model=os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME"),
        messages=messages,
        temperature=0.5
    )
    return res.choices[0].message.content

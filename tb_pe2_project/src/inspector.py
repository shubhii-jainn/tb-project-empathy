import os

def apply_inspector(client, inspector_prompt, prompt, question, output):
    messages = [
        {"role": "system", "content": inspector_prompt},
        {"role": "user", "content": f"Prompt: {prompt}\nQuestion: {question}\nOutput: {output}"}
    ]
    res = client.chat.completions.create(
        model=os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME"),
        messages=messages,
        temperature=0.3
    )
    # print(f"Inspector feedback: {res.choices[0].message.content}, question: {question}, output: {output}, \n")
    return res.choices[0].message.content

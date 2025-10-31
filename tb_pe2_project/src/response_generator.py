import os

def generate_responses(client, variants, questions):
    # client = get_openai_client()
    all_responses = []
    for prompt in variants:
        for q in questions:
            response = client.chat.completions.create(
                model=os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME"),
                messages=[{"role": "system", "content": prompt},
                          {"role": "user", "content": q}],
                temperature=0.7
            )
            all_responses.append({
                "prompt": prompt,
                "question": q,
                "response": response.choices[0].message.content
            })
    return all_responses

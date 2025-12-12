import os
import re

def score_empathy(client, question, response, empathy_prompt):
    # client = get_openai_client()
    message = [
        {"role": "system", "content": empathy_prompt},
        {"role": "user", "content": f"Question: {question}\nResponse: {response}\nRate empathy as 0, 1 or 2."}
    ]
    result = client.chat.completions.create(
        model=os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME"),
        messages=message,
        temperature=0.0
    )
    # score = int(result.choices[0].message.content.strip())
    content = result.choices[0].message.content.strip()
    # Parse the first number (0,1,2) at the start, then rest as reason
    match = re.match(r"^\s*([012])[\.\:\-\)]\s*(.*)", content, re.DOTALL)
    if not match:
        raise ValueError(f"Could not parse empathy rating from: {content}")
    score = int(match.group(1))
    reason = match.group(2)
    # print(f"Empathy score: {score}, Reason: {reason}, question: {question}, response: {response} \n")
    return score, reason

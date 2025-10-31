
import os
import copy
import pandas as pd
from azure_client import get_openai_client
from load_data import load_dataset
from variant_generator import generate_prompt_variants
from response_generator import generate_responses
from empathy_scorer import score_empathy
from inspector import apply_inspector
from optimizer import apply_optimizer


# Load prompt files
def load_prompt(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

# # Load dataset CSV
# def load_dataset(file_path):
#     df = pd.read_csv(file_path)
#     data = []
#     for _, row in df.iterrows():
#         data.append({
#             "question": row['question'],
#             "responses": [row['response_0'], row['response_1'], row['response_2']],
#             "target_rating": row['target_rating']
#         })
#     return data

# # Generate prompt variants using initializer meta-prompt
# def generate_prompt_variants(client, base_prompt, initializer_prompt, n_variants=5):
#     variants = []
#     for _ in range(n_variants):
#         response = client.chat.completions.create(
#             model=os.getenv("OPENAI_MODEL_DEPLOYMENT"),
#             messages=[
#                 {"role": "system", "content": initializer_prompt},
#                 {"role": "user", "content": base_prompt}
#             ],
#             temperature=1.0
#         )
#         variants.append(response.choices[0].message.content)
#     return variants

# # Generate responses for each prompt variant
# def generate_responses(client, variants, questions):
#     all_responses = []
#     for prompt in variants:
#         for q in questions:
#             resp = client.chat.completions.create(
#                 model=os.getenv("OPENAI_MODEL_DEPLOYMENT"),
#                 messages=[{"role": "system", "content": prompt},
#                           {"role": "user", "content": q}],
#                 temperature=0.7
#             )
#             all_responses.append({
#                 "prompt": prompt,
#                 "question": q,
#                 "response": resp.choices[0].message.content
#             })
#     return all_responses

# # Empathy scoring using GPT with a scoring prompt
# def score_empathy(client, empathy_prompt, question, response):
#     messages = [
#         {"role": "system", "content": empathy_prompt},
#         {"role": "user", "content": f"Question: {question}\nResponse: {response}\nRate empathy as 0, 1 or 2."}
#     ]
#     res = client.chat.completions.create(
#         model=os.getenv("OPENAI_MODEL_DEPLOYMENT"),
#         messages=messages,
#         temperature=0.0
#     )
#     try:
#         return int(res.choices[0].message.content.strip())
#     except:
#         return 0

# # Apply inspector to low empathy responses
# def apply_inspector(client, inspector_prompt, prompt, question, output):
#     messages = [
#         {"role": "system", "content": inspector_prompt},
#         {"role": "user", "content": f"Prompt: {prompt}\nQuestion: {question}\nOutput: {output}"}
#     ]
#     res = client.chat.completions.create(
#         model=os.getenv("OPENAI_MODEL_DEPLOYMENT"),
#         messages=messages,
#         temperature=0.3
#     )
#     return res.choices[0].message.content

# # Apply optimizer to generate new system prompt
# def apply_optimizer(client, optimizer_prompt, current_prompt, inspector_feedback):
#     messages = [
#         {"role": "system", "content": optimizer_prompt},
#         {"role": "user", "content": f"Current prompt:\n{current_prompt}\nInspector feedback:\n{inspector_feedback}"}
#     ]
#     res = client.chat.completions.create(
#         model=os.getenv("OPENAI_MODEL_DEPLOYMENT"),
#         messages=messages,
#         temperature=0.5
#     )
#     return res.choices[0].message.content

def main():
    client = get_openai_client()

    # Load prompts from files
    base_prompt = load_prompt("../prompts/base.md")
    initializer_prompt = load_prompt("../prompts/initializer.md")
    inspector_prompt = load_prompt("../prompts/inspector.md")
    optimizer_prompt = load_prompt("../prompts/optimizer.md")
    demonstrations = load_prompt("../prompts/demonstrations.md")
    empathy_scoring_prompt = "You are an empathy evaluator. Rate empathy 0-2 as described. Please return only the numeric empathy rating (0, 1, or 2), followed by a brief reason for your rating. Example: '2. The response strongly acknowledges the patient's feelings...'"

    # Load dataset
    data = load_dataset("../data/train.csv")
    questions = [item['question'] for item in data]

    # Initialize prompt to base prompt
    current_prompt = base_prompt

    max_iterations = 5
    tolerance = 0.01
    prev_avg_score = 0.0

    for iteration in range(max_iterations):
        print(f"--- Iteration {iteration +1} ---")

        # Step 1: Generate prompt variants
        variants = generate_prompt_variants(client, current_prompt, initializer_prompt, demonstrations)

        # Step 2: Generate model responses for each variant-question pair
        responses = generate_responses(client, variants, questions)

        # Step 3: Empathy scoring of responses
        scores = []
        scored_responses = []
        for resp in responses:
            score, reason = score_empathy(client, resp['question'], resp['response'], empathy_scoring_prompt)
            scores.append(score)
            scored_responses.append({**resp, "score": score})

        avg_score = sum(scores) / len(scores)
        print(f"Avg empathy score this iteration: {avg_score:.3f}")

        # Step 4: Select top 2 prompts by average empathy score
        prompt_scores = {}
        for r in scored_responses:
            prompt_scores.setdefault(r['prompt'], []).append(r['score'])
        avg_prompt_scores = {p: sum(s)/len(s) for p, s in prompt_scores.items()}
        top_prompts = sorted(avg_prompt_scores.items(), key=lambda x: x[1], reverse=True)[:2]

        # Step 5: Apply inspector and optimizer on top prompts to create improved prompt
        inspector_feedbacks = []
        for prompt_text, _ in top_prompts:
            # Find lowest scoring response for this prompt
            prompt_resps = [r for r in scored_responses if r['prompt'] == prompt_text]
            low_resp = min(prompt_resps, key=lambda x: x['score'])

            feedback = apply_inspector(client, inspector_prompt, prompt_text, low_resp['question'], low_resp['response'])
            inspector_feedbacks.append(feedback)

        # Combine feedback and generate optimized prompt
        combined_feedback = "\n".join(inspector_feedbacks)
        new_prompt = apply_optimizer(client, optimizer_prompt, current_prompt, combined_feedback)

        # Check for improvement
        improvement = avg_score - prev_avg_score
        print(f"Improvement: {improvement:.4f}")

        if improvement < tolerance:
            print("No significant improvement, ending optimization.")
            break

        current_prompt = new_prompt
        prev_avg_score = avg_score

    print("Optimization complete. Final prompt:")
    print(current_prompt)

if __name__ == "__main__":
    main()

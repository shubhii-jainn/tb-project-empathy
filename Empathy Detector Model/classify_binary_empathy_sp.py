#!/usr/bin/env python3
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from openai import AzureOpenAI
import matplotlib.pyplot as plt
import itertools


# —— 1. Azure OpenAI client setup —— #
client = AzureOpenAI(
    api_key        = os.getenv("OPENAI_API_KEY"),
    azure_endpoint   = os.getenv("OPENAI_API_ENDPOINT"),
    api_version= "2025-01-01-preview"
)

# —— 2. System prompt —— #
SYSTEM_PROMPT = """
Eres un evaluador de empatía. Para cada par Contexto + Respuesta, califica la respuesta en una escala de 0–2:
  0 – sin elementos empáticos.
  1 – algo de empatía, pero no cumple todas las pautas.
  2 – empatía fuerte y cumple todas las pautas.

Criterios a evaluar:
  • Invitación cortés a buscar atención médica cuando sea apropiado.
  • Tono personal e informativo — nunca robótico.
  • Ofrecimientos de ayuda adicional (“Avísame si puedo ayudarte en algo más.”).
  • Calidez y tranquilidad (“No te preocupes, estamos aquí para ayudarte.”).
""".strip()

# —— 3. Helpers —— #
def map_rating(rating):
    """Convert 2 to 1, keep 0 and 1 the same."""
    return 0 if rating == 0 else 1

def build_prompt(demos: pd.DataFrame, question: str, response: str):
    """
    Construct messages:
      - system prompt
      - few-shot demos from demos
      - final test query
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for _, row in demos.iterrows():
        messages.append({
            "role": "user",
            "content": f"Context: {row.question}\nResponse: {row.response}"
        })
        messages.append({
            "role": "assistant",
            "content": str(row.true_rating)
        })
    # add the test example
    messages.append({
        "role": "user",
        "content": f"Context: {question}\nResponse: {response}"
    })
    return messages

def classify_empathy(question: str, response: str, demos: pd.DataFrame) -> int:
    """
    Send a single few-shot query, return the predicted rating as int.
    """
    msgs = build_prompt(demos, question, response)
    resp = client.chat.completions.create(
        model=os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME") ,
        messages=msgs,
        temperature=0,
        max_tokens=1
    )
    return int(resp.choices[0].message.content.strip())

# —— 4. Load & reshape your CSV —— #
# CSV must have columns: id, question, response_0, response_1, response_2, target_rating
df = pd.read_csv("empathy_raw_sp_1 - empathy_raw.csv")

# Melt into long format
df_long = df.melt(
    id_vars=["id", "question"],
    value_vars=["response_0", "response_1", "response_2"],
    var_name="resp_col",
    value_name="response"
)
# Map resp_col → true_rating (0,1,2)
df_long["true_rating"] = df_long["resp_col"].str.split("_").str[1].astype(int)
df_long["true_rating"] = df_long["true_rating"].apply(map_rating)


# —— 5. Split by question id —— #
unique_ids = df_long["id"].unique()
train_ids, test_ids = train_test_split(
    unique_ids,
    test_size=0.3,
    random_state=42
)
train_df = df_long[df_long["id"].isin(train_ids)].reset_index(drop=True)
test_df  = df_long[df_long["id"].isin(test_ids)].reset_index(drop=True)

# —— 6. Evaluation routine —— #
def evaluate(df_eval: pd.DataFrame, train_df: pd.DataFrame, n_demos: int = 6):
    """
    For each row in df_eval, sample n_demos//3 examples
    from each rating bucket in train_df, then classify.
    """
    y_true, y_pred = [], []
    mistakes = []
    # precompute unique ratings
    ratings = sorted(train_df["true_rating"].unique())
    per_bucket = max(1, n_demos // len(ratings))

    for _, row in df_eval.iterrows():
        # manual, per‐bucket sampling (no groupby.apply)
        demos = []
        for r in ratings:
            bucket = train_df[train_df["true_rating"] == r]
            demos.append(bucket.sample(per_bucket, random_state=42))
        demos = pd.concat(demos, ignore_index=True)

        pred = classify_empathy(row.question, row.response, demos)
        pred = map_rating(pred)
        y_true.append(row.true_rating)
        y_pred.append(pred)

        if pred != row.true_rating:
            mistakes.append({
                "question":    row.question,
                "response":    row.response,
                "true_rating": row.true_rating,
                "predicted":   pred
            })

    acc = accuracy_score(y_true, y_pred)
    report = classification_report(y_true, y_pred, digits=3)
    return acc, report, mistakes, y_true, y_pred


# —— 7. Run and print results —— #
print("=== TRAIN SET RESULTS ===")
train_acc, train_report, train_mistakes, y_true, y_pred = evaluate(train_df, train_df)
print(f"Accuracy: {train_acc:.3f}\n{train_report}")
if train_mistakes:
    print("Misclassified on TRAIN:")
    for m in train_mistakes:
        print(f" Q: {m['question']}\n  R: {m['response']}\n  true={m['true_rating']}, pred={m['predicted']}\n")

print("=== TEST SET RESULTS ===")
test_acc, test_report, test_mistakes, y_true, y_pred = evaluate(test_df, train_df)
print(f"Accuracy: {test_acc:.3f}\n{test_report}")
if test_mistakes:
    print("Misclassified on TEST:")
    for m in test_mistakes:
        print(f" Q: {m['question']}\n  R: {m['response']}\n  true={m['true_rating']}, pred={m['predicted']}\n")

# Compute and print confusion matrix
# labels = [0, 1, 2]
labels = [0, 1]
cm = confusion_matrix(y_true, y_pred, labels=labels)
print("Confusion Matrix (rows=true, cols=pred):")
print(cm)
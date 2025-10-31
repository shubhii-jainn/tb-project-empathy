import pandas as pd

def load_dataset(file_path):
    df = pd.read_csv(file_path)
    data = []
    for _, row in df.iterrows():
        data.append({
            "question": row['question'],
            "responses": [row['response_0'], row['response_1'], row['response_2']],
            "target_rating": row['target_rating']
        })
    return data

if __name__ == "__main__":
    data = load_dataset("../data/train.csv")
    print(f"Loaded {len(data)} samples from train.csv")

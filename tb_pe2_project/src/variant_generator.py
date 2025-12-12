# # from azure_client import get_openai_client
# # import os

# # def generate_prompt_variants(client, base_prompt, initializer_prompt, n_variants=5):
# #     # client = get_openai_client()
# #     variants = []
# #     for i in range(n_variants):
# #         response = client.chat.completions.create(
# #             model=os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME"),
# #             messages=[
# #                 {"role": "system", "content": initializer_prompt},
# #                 {"role": "user", "content": base_prompt}
# #             ],
# #             temperature=1.0
# #         )
# #         variant_prompt = response.choices[0].message.content
# #         print(f"Generated variant {i+1}:\n{variant_prompt}\n")
# #         variants.append(variant_prompt)
# #     return variants


# import os
# from azure_client import get_openai_client
# import pandas as pd

# # def build_demo_block(csv_path, n_examples=5):
# #     df = pd.read_csv(csv_path)
# #     # Filter only examples with strong empathy rating (2)
# #     examples = df[df['target_rating'] == 2].sample(n=min(n_examples, len(df)))
# #     lines = []
# #     for _, row in examples.iterrows():
# #         lines.append(f"Question: {row['question']}\nResponse: {row['response_2']}\n")
# #     return "\n".join(lines)

# def build_demo_block(csv_path, n_examples=5):
#     df = pd.read_csv(csv_path)
#     demos = []
#     for i, row in df[df['target_rating'] == 2].sample(n_examples).iterrows():
#         demo = f"Question: {row['question']}\nResponse: {row['response_2']}\n"
#         demos.append(demo)
#     return "\n".join(demos)


# def generate_prompt_variants(client, base_prompt, initializer_prompt, n_variants=5):
#     client = get_openai_client()
#     variants = []
#     generation_config = {
#         "model": os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME"),
#         "temperature": 1.0,
#         "max_tokens": 150,  # Set max tokens for generated prompt here
#         "top_p": 1.0,
#         "frequency_penalty": 0.0,
#         "presence_penalty": 0.0,
#         "stop": None
#     }
#     # Usage
#     demo_block = build_demo_block("../data/train.csv", n_examples=5)
#     print(demo_block)
#     initializer_prompt = initializer_prompt.replace("{{max_tokens}}", "120")
#     initializer_prompt = initializer_prompt.replace("{{demos}}", demo_block)
    

#     for i in range(n_variants):
#         response = client.chat.completions.create(
#             messages=[
#                 {"role": "system", "content": initializer_prompt},
#                 {"role": "user", "content": base_prompt}
#             ],
#             **generation_config
#         )
#         variant_prompt = response.choices[0].message.content
#         print(f"Generated variant {i+1}:\n{variant_prompt}\n")
#         variants.append(variant_prompt)
#     return variants


from azure_client import get_openai_client
import os

def generate_prompt_variants(client, base_prompt, initializer_prompt, demonstrations, n_variants=5, max_tokens=1500):
    """
    Generate prompt variants by filling in the initializer template with demonstrations
    and calling the API to generate variants of the base prompt.
    """
    # Fill in the template variables in initializer_prompt
    filled_initializer = initializer_prompt.replace("{{n_demo}}", str(len(demonstrations.split("**Example")) - 1))
    filled_initializer = filled_initializer.replace("{{demos}}", demonstrations)
    filled_initializer = filled_initializer.replace("{{max_tokens}}", str(max_tokens))
    
    # Remove the guidance template tags (handlebars-style)
    filled_initializer = filled_initializer.replace("{{#system~}}", "")
    filled_initializer = filled_initializer.replace("{{~/system}}", "")
    filled_initializer = filled_initializer.replace("{{#user~}}", "")
    filled_initializer = filled_initializer.replace("{{~/user}}", "")
    filled_initializer = filled_initializer.replace("{{#assistant~}}", "")
    filled_initializer = filled_initializer.replace("{{~/assistant}}", "")
    filled_initializer = filled_initializer.replace('{{gen "instruction" [[GENERATION_CONFIG]]}}', "")
    
    variants = []
    
    for i in range(n_variants):
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_CHAT_DEPLOYMENT_NAME"),
            messages=[
                {"role": "system", "content": filled_initializer},
                {"role": "user", "content": f"Based on the base prompt below, generate an improved system prompt that incorporates empathy components:\n\n{base_prompt}"}
            ],
            temperature=1.0,
            max_tokens=max_tokens
        )
        
        variant_prompt = response.choices[0].message.content.strip()
        print(f"Generated variant {i+1}:\n{variant_prompt}\n")
        variants.append(variant_prompt)
    
    return variants
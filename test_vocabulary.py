import json
from llm_sdk import Small_LLM_Model

model = Small_LLM_Model(trust_remote_code=False)

vocab_path = model.get_path_to_vocab_file()

with open(vocab_path, "r", encoding="utf-8") as file:
    vocab = json.load(file)

print("Vocabulary path:", vocab_path)
print("Vocabulary entries:", len(vocab))

for token, token_id in list(vocab.items())[:30]:
    print(token_id, repr(token))
id_to_token = {
    token_id: token
    for token, token_id in vocab.items()
}

print(id_to_token[15])
print(id_to_token[16])
print(id_to_token[17])
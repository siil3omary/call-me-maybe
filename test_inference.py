# import time

# import numpy as np
# import torch
# from llm_sdk import Small_LLM_Model


# def main() -> None:
#     """Test the public LLM SDK inference pipeline."""
#     print("Loading model...")

#     start = time.perf_counter()

#     model = Small_LLM_Model(
#         model_name="Qwen/Qwen3-0.6B",
#         trust_remote_code=False,
#     )

#     print(f"Model loaded in {time.perf_counter() - start:.2f}s")

#     prompt = "The capital of France is"

#     input_ids: list[int] = model.encode(prompt).tolist()[0]

#     print(f"Prompt: {prompt}")
#     print(f"Token IDs: {input_ids}")

#     start = time.perf_counter()

#     logits = np.asarray(
#         model.get_logits_from_input_ids(input_ids)
#     )

#     elapsed = time.perf_counter() - start

#     next_token = int(np.argmax(logits))

#     print(f"Logits shape: {logits.shape}")
#     print(f"Inference time: {elapsed:.3f}s")
#     print(f"Selected token ID: {next_token}")
#     print(f"Selected token: {model.decode([next_token])!r}")

#     print("\nTokenizer assets:")
#     print(model.get_path_to_vocab_file())
#     print(model.get_path_to_merges_file())
#     print(model.get_path_to_tokenizer_file())
#     text = "Hello world!"

#     tokens = model.encode(text)
#     ids = tokens.tolist()[0]

#     print("Original text:", text)
#     print("Token IDs:", ids)
#     print("Number of tokens:", len(ids))

#     for token_id in ids:
#         print(token_id, "->", repr(model.decode([token_id])))
#     prompt = "The sum of 20 and 22 is"

#     input_ids = model.encode(prompt).tolist()[0]
#     generated_ids: list[int] = []

#     for step in range(10):

#         logits = model.get_logits_from_input_ids(input_ids)

#         next_id = int(np.argmax(logits))

#         input_ids.append(next_id)
#         generated_ids.append(next_id)

#         print(
#             f"Step {step + 1}: "
#             f"{model.decode(generated_ids)!r}"
#         )

#     print("Final response:", model.decode(generated_ids))

# if __name__ == "__main__":
#     main()


# import numpy as np
# from llm_sdk import Small_LLM_Model

# model = Small_LLM_Model(trust_remote_code=False)
# prompt = "The sum of 20 and 22 is"
# allowed_ids = []

# for digit in "0123456789":
#     ids = model.encode(digit).tolist()[0]

#     allowed_ids.extend(ids)

# print("Allowed IDs:", allowed_ids)

# for token_id in allowed_ids:
#     print(token_id, model.decode([token_id]))
# prompt = "The sum of 20 and 22 is "

# input_ids = model.encode(prompt).tolist()[0]

# logits = np.asarray(
#     model.get_logits_from_input_ids(input_ids)
# )

# print("Vocabulary size:", len(logits))
# masked_logits = np.full(len(logits), -np.inf)

# masked_logits[allowed_ids] = logits[allowed_ids]

# next_id = int(np.argmax(masked_logits))
# normal_id = int(np.argmax(logits))

# print("Normal token:", repr(model.decode([normal_id])))
# print("Masked token:", repr(model.decode([next_id])))
# generated_ids = []

# for step in range(2):
#     logits = np.asarray(
#         model.get_logits_from_input_ids(input_ids)
#     )

#     masked_logits = np.full(len(logits), -np.inf)

#     masked_logits[allowed_ids] = logits[allowed_ids]

#     if not np.isfinite(masked_logits).any():
#         raise ValueError("No valid tokens available")

#     next_id = int(np.argmax(masked_logits))

#     input_ids.append(next_id)
#     generated_ids.append(next_id)

#     print("Generated:", model.decode(generated_ids))

# print("Result:", model.decode(generated_ids))


# allowed_words = ["cat", "car", "dog"]


# def get_allowed_chars(prefix: str) -> list[str]:
#     allowed = set()

#     for word in allowed_words:
#         if word.startswith(prefix):
#             if len(word) > len(prefix):
#                 allowed.add(word[len(prefix)])

#     return sorted(allowed)


# print(get_allowed_chars(""))
# print(get_allowed_chars("c"))
# print(get_allowed_chars("ca"))
# print(get_allowed_chars("d"))
# print(get_allowed_chars("do"))


# def is_complete(prefix: str) -> bool:
#     return prefix in allowed_words


# print(is_complete("ca"))
# print(is_complete("cat"))
# print(is_complete("dog"))
import re


def is_valid_prefix(text: str) -> bool:
    """Check if text can become valid JSON."""
    opening = '{"age":'

    if opening.startswith(text):
        return True

    if not text.startswith(opening):
        return False

    value = text[len(opening):]

    return re.fullmatch(
        r"(?:0|[1-9][0-9]*)\}?",
        value
    ) is not None


def is_complete(text: str) -> bool:
    """Check if the JSON object is complete."""
    return re.fullmatch(
        r'\{"age":(?:0|[1-9][0-9]*)\}',
        text
    ) is not None


tests = [
    "",
    "{",
    '{"age"',
    '{"age":',
    '{"age":2',
    '{"age":23',
    '{"age":23}',
    '{"age":"hello"',
    '{"age":true',
    '{"age":023',
]

for text in tests:
    print(
        f"{text!r:25} "
        f"Valid: {is_valid_prefix(text)!s:6} "
        f"Complete: {is_complete(text)}"
    )
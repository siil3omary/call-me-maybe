from src.engine import FunctionCallingEngine

engine = FunctionCallingEngine(
    model_name="Qwen/Qwen3-0.6B"
)

result = engine.generate(
    prompt="Greet Ayman",
    functions=functions
)

print(result)
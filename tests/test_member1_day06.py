from pipeline.day06_llm_client import MockLLM
def test_llm(): assert MockLLM().complete("hi")=="Echo: hi"

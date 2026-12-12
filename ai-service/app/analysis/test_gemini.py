from gemini_client import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain what Express.js is in exactly two sentences."
)

print(response.text)

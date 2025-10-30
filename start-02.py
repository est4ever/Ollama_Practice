#Using Ollama Library
import ollama
response = ollama.list()
'''
# === Chat Example ===
res = ollama.chat(
    model="llama3.2",
    messages = [
        {"role": "user", "content": "Why is the sky blue"}
    ]
)
#print(res["message"]["content"])

res = ollama.chat(
    model="llama3.2",
    messages = [
        {"role": "user", 
         "content": "What forms a rainbow and makes it colorful?",
        },
    ],
    stream = True,
)   
#for chunk in res:
    #print(chunk["message"]["content"], end="", flush=True)
'''
res = ollama.generate(
    model = "llama3.2",
    prompt = "Why is the sky blue?",
)

print(ollama.show("llama3.2"))

#Add the modelfile here
modelfile = """
FROM llama3.2
PARAMETER temperature 0.3
SYSTEM "You are a very smart assistant who answers questions succinctly and informatively."
"""
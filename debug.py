import ollama

response = ollama.chat(
    model='mimo-qwen',
    messages=[
        {
            'role': 'user',
            'content': 'Describe brevemente qué ves en esta imagen:',
            'images': ['image.png']
        }
    ]
)

print(response['message']['content'])
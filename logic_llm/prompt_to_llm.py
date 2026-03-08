import requests
import json

def query_ollama(prompt: str, screenshot_img: str = ''): #, screenshot_img: str = ''
    payload = {
            'model': 'dolphin3:latest',  # Ensure 'llava' model is pulled in Ollama
            'messages': [
                {
                    'role': 'user',
                    'content': prompt,    # The text question
                    #'images': [screenshot_img if screenshot_img else None] # The base64 image data in an array
                }
            ],
            'stream': True # Enable response streaming
        }

    response = requests.post(
        'http://localhost:11434/api/chat',
        json=payload,  # Send as JSON
        stream = True #Enable response streaming
    )
    full_response = ""
    # Iterate over each line of the streamed response
    for line in response.iter_lines():
        if line:
            try:
                data = json.loads(line.decode('utf-8'))
                # Extract the 'content' from the 'message' field in each chunk
                if "content" in data.get("message", {}):
                    yield data["message"]["content"]
                    # full_response += chunk
            except json.JSONDecodeError:
                print(f"\nWarning: Could not decode JSON from line: {line.decode('utf-8')}", flush=True)
        
    # # You can return full_response_text here if you need it for further processing
    # return full_response

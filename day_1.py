import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("qroqcloud")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
model = "llama-3.3-70b-versatile"

message = {
"role": "user",   # ya mde tumi user cha prompt dakhavaych aahe mnje tumcha role konta aahe he dakhavaych aahe he kam krto
"content": "explain the concept of machine learning in simple terms." # ite aapn prompt deu shkto whatever you want to ask the model
}


messages = [message] # in this step, we are creating a list of messages that will be sent to the model. You can add more messages to this list if you want to have a conversation with the model.

response = client.chat.completions.create( 
       # in this step, we are sending the messages to the model and getting the response. The model will generate a response based on the messages we sent.
    model=model,      #specify the model to use
    messages=messages     # specify the messages to send to the model # type: ignore
)

answer = response.choices[0].message.content  # in this step, we are extracting the content of the response from the model. The response is a list of choices, and we are getting the content of the first choice.

print("Response from the model:")
print(answer)   
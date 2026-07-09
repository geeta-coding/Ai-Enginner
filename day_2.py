import os  # in this step, we are importing the os module, which allows us to interact with the operating system and access environment variables.
from dotenv import load_dotenv # importing the load_dotenv function from the dotenv module, which allows us to load environment variables from a .env file.
from groq import Groq 
load_dotenv()

my_api_key = os.getenv("qroqcloud")

if not my_api_key :
    raise ValueError("API Key is not found...")
client = Groq(api_key=my_api_key)
model = "llama-3.3-70b-versatile"

message = {
    "role" :"system",
    "content":"Act as a experienced and professional computer science lecturer and provide the best answer to the user."
}
message = {
    "role":"user",
    "content":"explain the concept of Data Structures."
}
messages = [message]
response = client.chat.completions.create(
    model = model,
    messages = messages # type: ignore

)

answer = [response.choices[0].message.content]
print("Response from the model:")

print(answer)
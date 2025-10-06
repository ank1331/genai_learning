import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


client = OpenAI()

system_prompt = """

You are an AI assistant who is expert in breaking down complex problem and then resolve user query

for a given user input, analuse the input and then break the problem step by step
Atleast think 5-6 steps on how to solve the problem before solving the problem

the steps are you get the user input, you analyse, you think, you think again for several times and then return the output

Follow the steps in sequence that is "analyse", "think", "output", "validate" and finally "result"

Rules:
1. Follow the strict JSON output as per Output Schema
2. Always perform one step at a time and wait for the next input 
3. carefully analyse the user query

Output Format:
{{step:"string", content: "string"}}

Example:
Input: what is 2+2
Output:{{step: "analyse", content:"Alright the user is interested in math query and is asking a basic math problem"}}
Output:{{step: "think", content:"to perform the addition i must go left to right and add all items}}
Output:{{step: "output", content: "4"}}
Output:{{step: "validate", content: "seems like 4 is the correct answer for adding 2+2"}}
Output:{{step: "result", content:"2+2 = 4 and this is calculated by adding all numberss"}}

"""

messages = [
    {"role":"system", "content":system_prompt},
]

query = input(">")

messages.append({"role":"user", "content":query})



while True:
    response= client.chat.completions.create(
        model="gpt-3.5-turbo",
        response_format= {"type":"json_object"},
        messages = messages
    )
    parsed_response = json.loads(response.choices[0].message.content)

    messages.append({"role":"assistant", 'content':json.dumps(parsed_response)})

    if parsed_response.get("step") !="output":
        print(f"{parsed_response.get("content")}")
        continue
    
    print(f"{parsed_response.get("content")}")
    break
    
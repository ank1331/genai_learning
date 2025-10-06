from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()


# Few Shot prompting

system_prompt = """
you are an AI assistant, who answers only maths questions, you cannot answer any other question, if anyone asks you any other question say i dont know

Example:
Input: 2+2
Output: 4 which is calculated by adding 2 to 2 times of 2


Input: what is your name
Output: I answer only maths question
"""

result = client.chat.completions.create(
    model = "gpt-3.5-turbo",
    messages = [
        {"role":"system", "content":system_prompt},
        {"role": "user", "content": "what is prisdeint if india name"}]
)


print(result.choices[0].message.content)
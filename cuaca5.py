import requests
from transformers import pipeline


API_KEY = "9547c82d65d2cb2639582d2cc273dc09"
CITY = "Jakarta"                      


print("turning on")
generator = pipeline("text-generation", model="gpt2", pad_token_id=50256)

tasks = []

def get_weather(city):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        data = requests.get(url).json()
        desc = data["weather"][0]["description"].capitalize()
        temp = int(data["main"]["temp"])
        return f"{desc}, {temp}°C"
    except:
        return "a little shy right now"

def reply(prompt):
    full_prompt = f"im your productivity assistant. Always reply in short, casual English with emojis: {prompt}"
    out = generator(
        full_prompt, 
        max_new_tokens=50,  
        truncation=True, 
        temperature=0.85, 
        top_p=0.9, 
        pad_token_id=50256,
        do_sample=True
    )
    text = out[0]["generated_text"].replace(full_prompt, "").strip().split("\n")[0][:130]
    if not text.endswith((".", "!", "?")):
        text += "!"
    return text + " Let's go!"

# Start
print("\n" + "="*55)
print("HI ! Your productivity bot is online ")
print("I can check weather, save tasks, and cheer you up!")
print("Type 'exit' to stop.")
print("="*55 + "\n")

while True:
    msg = input("You: ").strip()

    if msg.lower() in ["exit", "bye", "goodbye"]:
        print("Bot: Bye!")
        break

    elif "weather" in msg.lower():
        w = get_weather(CITY)
        ans = reply(f"Weather in {CITY} is {w}. Give a fun tip.")
        print(f"Bot: Weather → {w}")
        print(f"     {ans}\n")

    elif any(x in msg.lower() for x in ["task","todo","work","study","tomorrow","today"]):
        tasks.append(msg)
        ans = reply(f"User added task: {msg}. Give short motivation.")
        print(f"Bot: Saved! Task #{len(tasks)}")
        print(f"     {ans}")
        print(f"     Recent: {tasks[-3:]}\n")

    else:
        ans = reply(msg)
        print(f"Bot: {ans}\n")
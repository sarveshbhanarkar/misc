import os
import time
import random
import openai
from instagrapi import Client
from dotenv import load_dotenv

load_dotenv()

IG_USERNAME = os.getenv("IG_USERNAME")
IG_PASSWORD = os.getenv("IG_PASSWORD")
OPENAI_KEY = os.getenv("OPENAI_KEY")

openai.api_key = OPENAI_KEY

cl = Client()
cl.login(IG_USERNAME, IG_PASSWORD)

print("Logged in successfully as", IG_USERNAME)

def ai_reply(user_message):
    prompt = (
        "You are Sarvesh's loving girlfriend. "
        "Reply affectionately, playful, casual, and warm. "
        "Keep it short (1-3 sentences) and add emojis sometimes. "
        f"Message: {user_message}"
    )
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You are Sarvesh's girlfriend."},
            {"role":"user","content": prompt}
        ],
        max_tokens=100
    )
    return response.choices[0].message["content"].strip()

while True:
    print("Checking inbox...")
    inbox = cl.direct_pending_inbox() + cl.direct_threads()[:5]
    for thread in inbox:
        messages = cl.direct_messages(thread.id)
        for message in messages:
            if not message.is_sent_by_viewer:
                print(f"New message from {message.user_id}: {message.text}")
                cl.direct_indicate_activity(thread.id, True)
                time.sleep(random.randint(5, 20))
                cl.direct_indicate_activity(thread.id, False)
                reply = ai_reply(message.text)
                time.sleep(random.randint(2, 6))
                cl.direct_answer(thread.id, reply)
                print("Replied:", reply)
                time.sleep(random.randint(20, 60))
    time.sleep(random.randint(40, 80))

# Smart Chatbot by Sachin!

print("🤖 Namaste! Main Sachin ka AI Assistant hoon!")
print("Mujhse kuch bhi pucho!")
print("-----------------------------")

while True:
    sawal = input("Tum: ").lower()
    
    if "hello" in sawal or "hi" in sawal:
        print("Bot: Hello! Kaise ho? 😊")
    
    elif "kaise ho" in sawal:
        print("Bot: Main bilkul theek hoon! Aur tum? 😄")
    
    elif "naam" in sawal:
        print("Bot: Mera naam Sachin Bot hai! 🤖")
    
    elif "python" in sawal:
        print("Bot: Python ek bahut acchi language hai! 🐍")
    
    elif "github" in sawal:
        print("Bot: GitHub pe code daalo aur portfolio banao! 💻")
    
    elif "bye" in sawal:
        print("Bot: Bye! Milte hain phir! 👋")
        break
    
    else:
        print("Bot: Interesting sawal! Main abhi seekh raha hoon 🤔")

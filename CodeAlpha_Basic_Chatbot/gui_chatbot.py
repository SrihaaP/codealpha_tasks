import tkinter as tk

# Function to process user input
def send():
    user = entry.get().strip().lower()

    if user == "":
        return

    chat.insert(tk.END, "You: " + user + "\n")

    if user == "hello" or user == "hi":
        reply = "Hello! Welcome to CodeAlpha Basic Chatbot."

    elif user == "how are you":
        reply = "I am fine. Thank you!"

    elif user == "what is your name":
        reply = "My name is CodeAlpha Basic Chatbot."

    elif user == "what is python":
        reply = "Python is a powerful programming language. It supports AI, Data Science, Web Development, and Automation."

    elif user == "what is ai":
        reply = "AI stands for Artificial Intelligence. It enables machines to learn and make decisions."

    elif user == "who created python":
        reply = "Python was created by Guido van Rossum."

    elif user == "thank you":
        reply = "You're welcome!"

    elif user == "good morning":
        reply = "Good Morning! Have a wonderful day."

    elif user == "good evening":
        reply = "Good Evening! Hope you're doing well."

    elif user == "help":
        reply = "You can ask me about Python, AI, my name, or greet me."

    elif user == "what can you do":
        reply = "I can answer simple predefined questions."

    elif user == "bye":
        reply = "Goodbye! Have a nice day."
        chat.insert(tk.END, "Bot: " + reply + "\n\n")
        root.destroy()
        return

    else:
        reply = "Sorry! I can't understand your question. Please check the spelling and try again."

    chat.insert(tk.END, "Bot: " + reply + "\n\n")
    entry.delete(0, tk.END)


# Create main window
root = tk.Tk()
root.title("CodeAlpha Basic Chatbot")
root.geometry("600x500")
root.resizable(False, False)

# Chat display area
chat = tk.Text(root, width=70, height=22, font=("Arial", 11))
chat.pack(pady=10)

# Input box
entry = tk.Entry(root, width=50, font=("Arial", 11))
entry.pack(pady=5)

# Send button
button = tk.Button(root, text="Send", command=send, width=10)
button.pack(pady=10)

# Run the application
root.mainloop()
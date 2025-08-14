import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import pyttsx3

# Initialize speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)

# Speak function
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Evaluate expression and update history
def evaluate():
    expression = entry.get()
    try:
        result = str(eval(expression))
        history_listbox.insert(tk.END, f"{expression} = {result}")
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        speak(f"The result is {result}")
    except:
        messagebox.showerror("Error", "Invalid Expression")
        speak("Invalid Expression")

# Clear entry
def clear():
    entry.delete(0, tk.END)

# Voice input function
def voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening...")
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            entry.delete(0, tk.END)
            entry.insert(0, text)
            speak(f"You said {text}")
        except:
            speak("Sorry, could not understand")
            messagebox.showerror("Error", "Could not understand voice")

# GUI Setup
root = tk.Tk()
root.title("Smart Calculator with Voice & History")
root.geometry("400x500")
root.config(bg="#f4f4f4")

entry = tk.Entry(root, font=('Arial', 20), bd=5, relief=tk.RIDGE, justify='right')
entry.pack(pady=10, fill=tk.X, padx=10)

btn_frame = tk.Frame(root)
btn_frame.pack()

buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('.', '0', '=', '+')
]

for row in buttons:
    row_frame = tk.Frame(btn_frame)
    row_frame.pack()
    for char in row:
        action = evaluate if char == '=' else lambda ch=char: entry.insert(tk.END, ch)
        tk.Button(row_frame, text=char, font=('Arial', 16), width=5, command=action).pack(side=tk.LEFT, padx=2, pady=2)

tk.Button(root, text="Clear", font=('Arial', 14), bg="orange", command=clear).pack(pady=5)
tk.Button(root, text="🎤 Voice Input", font=('Arial', 14), bg="lightblue", command=voice_input).pack(pady=5)

tk.Label(root, text="History", font=('Arial', 12, 'bold')).pack()
history_listbox = tk.Listbox(root, height=8, font=('Courier', 12))
history_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

root.mainloop()

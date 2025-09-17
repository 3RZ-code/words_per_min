from tkinter import *
import tkinter.font as FontMSG
import tkinter.messagebox 

words = 0
loop = 0
distance = 10
full_text = []
time = 0


msg = None

with open("text.txt", "r") as file:
    msg = file.read()

max_words = msg.replace("–", "").split(" ")
max_words.remove("")

def check_text(event):
    global full_text
    if len(entry.get()) <= len(full_text):
        for i in range(len(entry.get())):
            if full_text[i]["text"] == entry.get()[i]:
                full_text[i].config(fg="green")
            else:
                full_text[i].config(fg="red")

    for i in range(len(entry.get()), len(full_text)):
        full_text[i].config(fg="black")
    if compare_text(msg):
        for i in full_text:
            i.destroy()
        global distance, loop
        full_text = []
        distance = 10
        create_text()
        fill_with_text(msg)
        entry.delete(0, END)
        loop += 1

def fill_with_text(msg):
    global full_text, distance
    for txt in msg:
        full_text.append(Label(text=f"{txt}", font=("Arial", 20)))
        if len(full_text) < 2:
            full_text[-1].place(x=distance, y=40)
        else:
            full_text[-1].place(x= distance , y=40)
        distance += list_of_distance[full_text[-1]["text"]]

def compare_text(msg):
    if msg == entry.get():
        return True

def create_text():
    global max_words, msg
    if len(max_words) > 5:
        words_to_msg = []
        for i in range(5):
            words_to_msg.append(max_words[i])
        for i in range(5):
            del max_words[0]
        msg = " ".join(word for word in words_to_msg)
    else:
        words_to_msg = []
        for word in max_words:
            words_to_msg.append(word)
            msg = " ".join(word for word in words_to_msg)

def update_time():
    global time, loop
    if time != 60:
        entry.config(state="normal")
        time += 1
        if 60 - time > 9:
            timer.config(text=f"00:{60-time}")
        else: 
            timer.config(text=f"00:0{60-time}")
        window.after(1000, update_time)
    else:
        entry.config(state="disabled")
        time = 0
        timer.config(text=f"01:00")
        word_per_minute()
        loop = 0

def word_per_minute():
    global words, loop
    obj_table = entry.get().split()
    msg_table = msg.split()
    for i in range(len(obj_table) if len(obj_table )< len(msg_table) else len(msg_table)):
        if obj_table[i] == msg_table[i]:
            words += 1
    words = words + 5 * loop
    tkinter.messagebox.showinfo(title="Score", message=f"Your score: {words} per minute")
    

window = Tk()
window.geometry("600x400")
window.title("typing speed test")

font = FontMSG.Font(family="Arial", size=20)
list_of_distance = {}
timer = Label(text="01:00", font=("Arial",20))
timer.place(x=270, y=10)
num = [f"{i}" for i in range(10)]
special_chars = [" ", ",", ".", '"', "'", "–","ś","ę", "ó", "ż", "[", "]", "ł", "ź", "Ś", "Ę", "Ó", "Ż", "Ł", "Ź", "(", ")", "{", "}", "Ć", "ć", "ą", "Ą", "-", "+", "*", "/"]
special_chars.extend(num)
for char in special_chars:
    list_of_distance[char] = font.measure(char) + 1
for char in range(ord("A"), ord("Z")+1):
    list_of_distance[chr(char)] = font.measure(chr(char))+1
for char in range(ord("a"), ord("z")+1):
    list_of_distance[chr(char)] = font.measure(chr(char))+1

create_text()

fill_with_text(msg)
entry = Entry(width=38, font=("Arial", 20), state="disabled")
entry.place(x=10, y=70)
entry.bind("<KeyRelease>", check_text)

start_button = Button(text="Start", command=update_time)
start_button.place(y=120, x=280)

window.mainloop()
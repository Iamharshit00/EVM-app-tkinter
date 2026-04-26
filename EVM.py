import customtkinter as tk
from PIL import Image, ImageTk, ImageSequence

# Functions
def clear_screen():
    for widget in main_frame.winfo_children():
        widget.destroy()

def show_frame(frame):
    frame.tkraise()

def animate(index=0):
    frame = frames[index]
    label.configure(image=frame)
    root.after(50, animate, (index + 1) % len(frames))

def end_voting():
    clear_screen()
    end_label = tk.CTkLabel(main_frame, text_color="#ffffff", text="Voting has ended. Thank you for participating!", font=("Bold", 16))
    end_label.pack(pady=20)
    Exit_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Exit", command=root.destroy)
    Exit_button.pack(pady=10)

def Vote_sports_captain():
    clear_screen()
    sports_captain_label = tk.CTkLabel(main_frame, text_color="#ffffff", text="Vote for Sports Captain :- ", font=("Bold", 16))
    sports_captain_label.pack(pady=10)
    sc_button1 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 1", command=sc_candidate1)
    sc_button1.pack(pady=5) 
    sc_button2 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 2", command=sc_candidate2)
    sc_button2.pack(pady=5)
    sc_button3 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 3", command=sc_candidate3)    
    sc_button3.pack(pady=5)

def vote_green_house():
    clear_screen()
    green_house_file = open("house.txt", "a")
    green_house_file.write(f"Name: {user_name}, Class: {user_class} , house: Green\n")
    green_house_file.close()
    green_house_label = tk.CTkLabel(main_frame, text_color="#ffffff", text="Vote for Green House captain:-", font=("Bold", 16))
    green_house_label.pack(pady=10)
    ghc_candidate1_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 1", command=ghc_candidate1)
    ghc_candidate1_button.pack(pady=5)
    ghc_candidate2_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 2", command=ghc_candidate2)
    ghc_candidate2_button.pack(pady=5)
    ghc_candidate3_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 3", command=ghc_candidate3)
    ghc_candidate3_button.pack(pady=5)


def vote_blue_house():
    clear_screen()
    blue_house_file = open("house.txt", "a")
    blue_house_file.write(f"Name: {user_name}, Class: {user_class} , house: Blue\n")
    blue_house_file.close()
    blue_house_label = tk.CTkLabel(main_frame, text_color="#ffffff", text="Vote for Blue House captain:-", font=("Bold", 16))
    blue_house_label.pack(pady=10)
    bhc_candidate1_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 1", command=bhc_candidate1)
    bhc_candidate1_button.pack(pady=5)
    bhc_candidate2_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 2", command=bhc_candidate2)
    bhc_candidate2_button.pack(pady=5)
    bhc_candidate3_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 3", command=bhc_candidate3)
    bhc_candidate3_button.pack(pady=5)

def vote_red_house():
    clear_screen()
    red_house_file = open("house.txt", "a")
    red_house_file.write(f"Name: {user_name}, Class: {user_class} , house: Red\n")
    red_house_file.close()
    red_house_label = tk.CTkLabel(main_frame, text_color="#ffffff", text="Vote for Red House captain:-", font=("Bold", 16))
    red_house_label.pack(pady=10)
    rhc_candidate1_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 1", command=rhc_candidate1)
    rhc_candidate1_button.pack(pady=5)
    rhc_candidate2_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 2", command=rhc_candidate2)
    rhc_candidate2_button.pack(pady=5)
    rhc_candidate3_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 3", command=rhc_candidate3)
    rhc_candidate3_button.pack(pady=5)

def vote_yellow_house():
    clear_screen()
    yellow_house_file = open("house.txt", "a")
    yellow_house_file.write(f"Name: {user_name}, Class: {user_class} , house: Yellow\n")
    yellow_house_file.close()
    yellow_house_label = tk.CTkLabel(main_frame, text_color="#ffffff", text="Vote for Yellow House captain:-", font=("Bold", 16))
    yellow_house_label.pack(pady=10)
    yhc_candidate1_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 1", command=yhc_candidate1)
    yhc_candidate1_button.pack(pady=5)
    yhc_candidate2_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 2", command=yhc_candidate2)
    yhc_candidate2_button.pack(pady=5)
    yhc_candidate3_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="candidate 3", command=yhc_candidate3)
    yhc_candidate3_button.pack(pady=5)
    end_voting()

def What_is_your_house():
    clear_screen()
    house_label = tk.CTkLabel(main_frame, text_color="#ffffff", text="What is your House? :- ", font=("Bold", 16))
    house_label.pack(pady=10)
    house_button1 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Green House", command=vote_green_house)
    house_button1.pack(pady=5) 
    house_button2 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Blue House", command=vote_blue_house)
    house_button2.pack(pady=5)
    house_button3 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Red House", command=vote_red_house)    
    house_button3.pack(pady=5)
    house_button4 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Yellow House", command=vote_yellow_house)
    house_button4.pack(pady=5)

def vote_headgirl():
    clear_screen()
    headgirl = tk.CTkLabel(main_frame, text_color="#ffffff", text="Vote for Headgirl :- ", font=("Bold", 16))
    headgirl.pack(pady=10)
    hg_button1 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 1", command=hg_candidate1)
    hg_button1.pack(pady=5) 
    hg_button2 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 2", command=hg_candidate2)
    hg_button2.pack(pady=5)
    hg_button3 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 3", command=hg_candidate3)    
    hg_button3.pack(pady=5)

def vote_headboy():
    clear_screen()
    
    headboy = tk.CTkLabel(main_frame, text_color="#ffffff", text="Vote for Head boy :- ", font=("Bold", 16))
    headboy.pack(pady=10)

    hb_button1 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 1", command=hb_candidate1)
    hb_button1.pack(pady=5)

    hb_button2 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 2", command=hb_candidate2)
    hb_button2.pack(pady=5)

    hb_button3 = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Candidate 3", command=hb_candidate3)
    hb_button3.pack(pady=5)

def sc_candidate3():
    sc_candidate3_file = open("sc_Candidate3.txt", "a")
    sc_candidate3_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    sc_candidate3_file.close()
    What_is_your_house()

def sc_candidate2():
    sc_candidate2_file = open("sc_Candidate2.txt", "a")
    sc_candidate2_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    sc_candidate2_file.close()
    What_is_your_house()

def sc_candidate1():
    sc_candidate1_file = open("sc_Candidate1.txt", "a")
    sc_candidate1_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    sc_candidate1_file.close()
    What_is_your_house()

def bhc_candidate3():
    bhc_candidate3_file = open("bhc_Candidate3.txt", "a")
    bhc_candidate3_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    bhc_candidate3_file.close()
    end_voting()

def bhc_candidate2():
    bhc_candidate2_file = open("bhc_Candidate2.txt", "a")
    bhc_candidate2_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    bhc_candidate2_file.close()
    end_voting()

def bhc_candidate1():
    bhc_candidate1_file = open("bhc_Candidate1.txt", "a")
    bhc_candidate1_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    bhc_candidate1_file.close()
    end_voting()

def yhc_candidate3():
    yhc_candidate3_file = open("yhc_Candidate3.txt", "a")
    yhc_candidate3_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    yhc_candidate3_file.close()
    end_voting()

def yhc_candidate2():
    yhc_candidate2_file = open("yhc_Candidate2.txt", "a")
    yhc_candidate2_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    yhc_candidate2_file.close()
    end_voting()

def yhc_candidate1():
    yhc_candidate1_file = open("yhc_Candidate1.txt", "a")
    yhc_candidate1_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    yhc_candidate1_file.close()
    end_voting()

def rhc_candidate3():
    rhc_candidate3_file = open("rhc_Candidate3.txt", "a")
    rhc_candidate3_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    rhc_candidate3_file.close()
    end_voting()

def rhc_candidate2():
    rhc_candidate2_file = open("rhc_Candidate2.txt", "a")
    rhc_candidate2_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    rhc_candidate2_file.close()
    end_voting()

def rhc_candidate1():
    rhc_candidate1_file = open("rhc_Candidate1.txt", "a")
    rhc_candidate1_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    rhc_candidate1_file.close()
    end_voting()

def ghc_candidate3():
    ghc_candidate3_file = open("ghc_Candidate3.txt", "a")
    ghc_candidate3_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    ghc_candidate3_file.close()
    end_voting()

def ghc_candidate2():
    ghc_candidate2_file = open("ghc_Candidate2.txt", "a")
    ghc_candidate2_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    ghc_candidate2_file.close()
    end_voting()

def ghc_candidate1():
    ghc_candidate1_file = open("ghc_Candidate1.txt", "a")
    ghc_candidate1_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    ghc_candidate1_file.close()
    end_voting()

def hb_candidate3():
    hb_candidate3_file = open("hb_candidate 3.txt", "a")
    hb_candidate3_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    hb_candidate3_file.close()
    vote_headgirl()

def hb_candidate2():
    hb_candidate2_file = open("hb_candidate 2.txt", "a")
    hb_candidate2_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    hb_candidate2_file.close()
    vote_headgirl()

def hb_candidate1():
    hb_candidate1_file = open("hb_candidate 1.txt", "a")
    hb_candidate1_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    hb_candidate1_file.close()
    vote_headgirl()

def hg_candidate3():
    hg_candidate3_file = open("hg_candidate 3.txt", "a")
    hg_candidate3_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    hg_candidate3_file.close()
    Vote_sports_captain()

def hg_candidate2():
    hg_candidate2_file = open("hg_candidate 2.txt", "a")
    hg_candidate2_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    hg_candidate2_file.close()
    Vote_sports_captain()

def hg_candidate1():
    hg_candidate1_file = open("hg_candidate 1.txt", "a")
    hg_candidate1_file.write(f"Name: {user_name}, Class: {user_class} , done 1 Vote\n")
    hg_candidate1_file.close()
    Vote_sports_captain()
    
def submit_details():
    global user_name, user_class
    user_name = name.get()
    user_class = class_entry.get()
    try:
        user_class = int(user_class)
        if user_class < 1 or user_class > 12:
            class_error = tk.CTkLabel(main_frame, text_color="#ff4d4d", text="Class must be between 1 and 12.", font=("Arial", 12))
            class_error.pack()
        elif user_name == "" or user_class == "":
            name_error = tk.CTkLabel(main_frame, text_color="#ff4d4d", text="Name cannot be empty.", font=("Arial", 12))
            name_error.pack()
        elif not user_name == "" and not user_class == "":
            names_file = open("names.txt", "a")
            names_file.write(f"name: {user_name}, Class: {user_class}\n")
            names_file.close()
            vote_headboy()
    except ValueError:
        class_error = tk.CTkLabel(main_frame, text_color="#ff4d4d", text="Class must be a number.", font=("Arial", 12))
        class_error.pack()

tk.set_appearance_mode("light")
tk.set_default_color_theme("blue")

root = tk.CTk()
root.title("Voting application")
root.geometry("600x400")

# For icon (customtkinter doesn't support iconphoto like tkinter)
root.iconbitmap("logo1.ico")

# Load GIF
gif = Image.open("background.gif")
frames = [ImageTk.PhotoImage(frame.copy().resize((2000, 1200))) for frame in ImageSequence.Iterator(gif)]
label = tk.CTkLabel(root, text="")
label.place(x=0, y=0, relwidth=1, relheight=1)
animate()

# Main Frame
main_frame = tk.CTkFrame(root, fg_color="#1e1e2f", border_width=2, border_color="#3a3a55", bg_color="#1e1e2f")
main_frame.pack(pady=50, padx=50, fill="both", expand=True)

# UI inside ONE frame
title = tk.CTkLabel(main_frame, text="Enter your details for Voting :-", text_color="#ffffff", font=("Arial", 18, "bold"))
title.pack(pady=10)

name_label = tk.CTkLabel(main_frame, text="Name:", text_color="#cfcfe6", font=("Arial", 12))
name_label.pack()

name = tk.CTkEntry(main_frame, fg_color="#2a2a40", border_color="#4a4a70", text_color="white")
name.pack(pady=5)

class_label = tk.CTkLabel(main_frame, text="Class:", text_color="#cfcfe6", font=("Arial", 12))
class_label.pack()

class_entry = tk.CTkEntry(main_frame, fg_color="#2a2a40", border_color="#4a4a70", text_color="white")
class_entry.pack(pady=5)

submit_button = tk.CTkButton(main_frame, fg_color="#3b82f6", hover_color="#2563eb", text_color="white", text="Submit", command=submit_details)
submit_button.pack(pady=10)

root.mainloop()         
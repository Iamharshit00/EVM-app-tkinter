import tkinter as tk

root = tk.Tk()
root.title("Admin Panel")
root.geometry("500x300")        

logo = tk.PhotoImage(file="logo.png")
root.iconphoto(False, logo)

# Functions to handle button clicks
def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()

def count_votes(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
        line_count = len(lines)
    return line_count

def reset_EVM():
    clear_screen()
    def yes_reset():
        open("names.txt", "w").close()
        open("house.txt", "w").close()
        open("hb_candidate 1.txt", "w").close()
        open("hb_candidate 2.txt", "w").close()
        open("hb_candidate 3.txt", "w").close()
        open("hg_candidate 1.txt", "w").close()
        open("hg_candidate 2.txt", "w").close()
        open("hg_candidate 3.txt", "w").close()
        open("ghc_candidate1.txt", "w").close()
        open("ghc_candidate2.txt", "w").close()
        open("ghc_candidate3.txt", "w").close()
        open("bhc_candidate1.txt", "w").close()
        open("bhc_candidate2.txt", "w").close()
        open("bhc_candidate3.txt", "w").close()
        open("yhc_candidate1.txt", "w").close()
        open("yhc_candidate2.txt", "w").close()
        open("yhc_candidate3.txt", "w").close()
        open("rhc_Candidate1.txt", "w").close()
        open("rhc_Candidate2.txt", "w").close()
        open("rhc_Candidate3.txt", "w").close()
        open("sc_Candidate1.txt", "w").close()
        open("sc_Candidate2.txt", "w").close()
        open("sc_Candidate3.txt", "w").close()
        show_admin_menu()
    warning_message = tk.Label(root, text="Are you sure you want to reset the EVM? This action cannot be undone.", font=("Arial", 10))
    warning_message.pack(pady=10)
    yes_button = tk.Button(root, text="Yes", command=yes_reset)
    yes_button.pack(pady=5)
    no_button = tk.Button(root, text="No", command=show_admin_menu)
    no_button.pack(pady=5)

def house_captain():
    clear_screen()
    which_house_label = tk.Label(root, text="Which house's votes would you like to see?", font=("Arial", 12))
    which_house_label.pack(pady=10)
    red_button = tk.Button(root, text="Red House", command=red_house)
    red_button.pack(pady=5) 
    blue_button = tk.Button(root, text="Blue House", command=blue_house)
    blue_button.pack(pady=5)
    green_button = tk.Button(root, text="Green House", command=green_house)
    green_button.pack(pady=5)
    yellow_button = tk.Button(root, text="Yellow House", command=yellow_house)
    yellow_button.pack(pady=5)
    back_button = tk.Button(root, text="Back", command=show_admin_menu)
    back_button.pack(pady=10)

def red_house():
    clear_screen()
    red_house_label = tk.Label(root, text="Red House Votes", font=("Arial", 16, "bold"))
    red_house_label.pack()
    rhc_candidate1_label = tk.Label(root, text="rhc_Candidate 1 : " + str(count_votes("rhc_Candidate1.txt")), font=("Arial", 12))
    rhc_candidate1_label.pack()
    rhc_candidate2_label = tk.Label(root, text="rhc_Candidate 2 : " + str(count_votes("rhc_Candidate2.txt")), font=("Arial", 12))
    rhc_candidate2_label.pack()
    rhc_candidate3_label = tk.Label(root, text="rhc_Candidate 3 : " + str(count_votes("rhc_Candidate3.txt")), font=("Arial", 12))
    rhc_candidate3_label.pack()
    rh_Back_button = tk.Button(root, text="Back", command=house_captain)
    rh_Back_button.pack(pady=10)


def blue_house():
    clear_screen()
    blue_house_label = tk.Label(root, text="Blue House Votes", font=("Arial", 16, "bold"))
    blue_house_label.pack()
    bhc_candidate1_label = tk.Label(root, text="bhc_Candidate 1 : " + str(count_votes("bhc_Candidate1.txt")), font=("Arial", 12))
    bhc_candidate1_label.pack()
    bhc_candidate2_label = tk.Label(root, text="bhc_Candidate 2 : " + str(count_votes("bhc_Candidate2.txt")), font=("Arial", 12))
    bhc_candidate2_label.pack()
    bhc_candidate3_label = tk.Label(root, text="bhc_Candidate 3 : " + str(count_votes("bhc_Candidate3.txt")), font=("Arial", 12))
    bhc_candidate3_label.pack()
    bh_Back_button = tk.Button(root, text="Back", command=house_captain)
    bh_Back_button.pack(pady=10)

def green_house():  
    clear_screen()
    green_house_label = tk.Label(root, text="Green House Votes", font=("Arial", 16, "bold"))
    green_house_label.pack()
    gh_candidate1_label = tk.Label(root, text="gh_Candidate 1 : " + str(count_votes("ghc_Candidate1.txt")), font=("Arial", 12))
    gh_candidate1_label.pack()
    gh_candidate2_label = tk.Label(root, text="gh_Candidate 2 : " + str(count_votes("ghc_Candidate2.txt")), font=("Arial", 12))
    gh_candidate2_label.pack()
    gh_candidate3_label = tk.Label(root, text="gh_Candidate 3 : " + str(count_votes("ghc_Candidate3.txt")), font=("Arial", 12))
    gh_candidate3_label.pack()
    gh_Back_button = tk.Button(root, text="Back", command=house_captain)
    gh_Back_button.pack(pady=10)

def yellow_house():
    clear_screen()
    yellow_house_label = tk.Label(root, text="Yellow House Votes", font=("Arial", 16, "bold"))
    yellow_house_label.pack()
    yhc_candidate1_label = tk.Label(root, text="yhc_Candidate 1 : " + str(count_votes("yhc_Candidate1.txt")), font=("Arial", 12))
    yhc_candidate1_label.pack()
    yhc_candidate2_label = tk.Label(root, text="yhc_Candidate 2 : " + str(count_votes("yhc_Candidate2.txt")), font=("Arial", 12))
    yhc_candidate2_label.pack()
    yhc_candidate3_label = tk.Label(root, text="yhc_Candidate 3 : " + str(count_votes("yhc_Candidate3.txt")), font=("Arial", 12))
    yhc_candidate3_label.pack()
    yh_Back_button = tk.Button(root, text="Back", command=house_captain)
    yh_Back_button.pack(pady=10)

def head_boy():
    clear_screen()
    head_boy_label = tk.Label(root, text="Head Boy Votes", font=("Arial", 16, "bold"))
    head_boy_label.pack()
    hb_candidate1_label = tk.Label(root, text="hb_Candidate 1 : " + str(count_votes("hb_candidate 1.txt")), font=("Arial", 12))
    hb_candidate1_label.pack()
    hb_candidate2_label = tk.Label(root, text="hb_Candidate 2 : " + str(count_votes("hb_candidate 2.txt")), font=("Arial", 12))
    hb_candidate2_label.pack()     
    hb_candidate3_label = tk.Label(root, text="hb_Candidate 3 : " + str(count_votes("hb_candidate 3.txt")), font=("Arial", 12))
    hb_candidate3_label.pack()
    hb_Back_button = tk.Button(root, text="Back", command=show_admin_menu)
    hb_Back_button.pack(pady=10)

def head_girl():
    clear_screen()
    head_girl_label = tk.Label(root, text="Head Girl Votes", font=("Arial", 16, "bold"))
    head_girl_label.pack()
    hg_candidate1_label = tk.Label(root, text="hg_Candidate 1 : " + str(count_votes("hg_candidate 1.txt")), font=("Arial", 12))
    hg_candidate1_label.pack()
    hg_candidate2_label = tk.Label(root, text="hg_Candidate 2 : " + str(count_votes("hg_candidate 2.txt")), font=("Arial", 12))
    hg_candidate2_label.pack()
    hg_candidate3_label = tk.Label(root, text="hg_Candidate 3 : " + str(count_votes("hg_candidate 3.txt")), font=("Arial", 12))
    hg_candidate3_label.pack()
    hg_Back_button = tk.Button(root, text="Back", command=show_admin_menu)
    hg_Back_button.pack(pady=10)

def Vote_sports_captain():
    clear_screen()
    sports_captain_label = tk.Label(root, text="Sports Captain Votes", font=("Arial", 16, "bold"))
    sports_captain_label.pack()
    sc_candidate1_label = tk.Label(root, text="sc_Candidate 1 : " + str(count_votes("sc_Candidate1.txt")), font=("Arial", 12))
    sc_candidate1_label.pack()
    sc_candidate2_label = tk.Label(root, text="sc_Candidate 2 : " + str(count_votes("sc_Candidate2.txt")), font=("Arial", 12))
    sc_candidate2_label.pack()
    sc_candidate3_label = tk.Label(root, text="sc_Candidate 3 : " + str(count_votes("sc_Candidate3.txt")), font=("Arial", 12))
    sc_candidate3_label.pack()
    sc_Back_button = tk.Button(root, text="Back", command=show_admin_menu)
    sc_Back_button.pack(pady=10)

def number_of_votes():
    clear_screen()
    votes_label = tk.Label(root, text="Total Number of Voters", font=("Arial", 16, "bold"))
    votes_label.pack()
    number_of_votes_label = tk.Label(root, text="Total Voters : " + str(count_votes("names.txt")), font=("Arial", 12))
    number_of_votes_label.pack()
    Show_all_votes_button = tk.Button(root, text="Show All Votes", command=show_all_votes)
    Show_all_votes_button.pack(pady=5)
    back_button = tk.Button(root, text="Back", command=show_admin_menu)
    back_button.pack(pady=10)

def show_all_votes():
    clear_screen()
    all_votes_label = tk.Label(root, text="Voters of which class?", font=("Arial", 16, "bold"))
    all_votes_label.pack()
    class_6_button = tk.Button(root, text="Class 6", command=class_6_votes)
    class_6_button.pack(pady=5) 
    class_7_button = tk.Button(root, text="Class 7", command=class_7_votes)
    class_7_button.pack(pady=5)
    class_8_button = tk.Button(root, text="Class 8", command=class_8_votes)
    class_8_button.pack(pady=5)
    class_9_button = tk.Button(root, text="Class 9", command=class_9_votes)
    class_9_button.pack(pady=5)
    class_10_button = tk.Button(root, text="Class 10", command=class_10_votes)
    class_10_button.pack(pady=5)
    back_button = tk.Button(root, text="Back", command=number_of_votes)
    back_button.pack(pady=10)

def class_6_votes():
    clear_screen()
    class_6_label = tk.Label(root, text="Votes from Class 6", font=("Arial", 16, "bold"))
    class_6_label.pack()
    n = 0
    scrollbar = tk.Scrollbar(root)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    class_6_voters = tk.Listbox(root, yscrollcommand=scrollbar.set)
    with open("names.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            if "Class: 6" in line:
                n += 1
                class_6_voters.insert(tk.END, line.strip())
    class_6_voters.pack(side=tk.LEFT, fill=tk.BOTH)
    scrollbar.config(command=class_6_voters.yview)
    back_button = tk.Button(root, text="Back", command=show_all_votes)
    back_button.pack(pady=10)
    number_of_votes_from_class_6_label = tk.Label(root, text="Total Votes from Class 6 : " + str(n), font=("Arial", 12))
    number_of_votes_from_class_6_label.pack(pady=5)

def class_7_votes():
    clear_screen()
    class_7_label = tk.Label(root, text="Votes from Class 7", font=("Arial", 16, "bold"))
    class_7_label.pack()
    n = 0
    scrollbar = tk.Scrollbar(root)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    class_7_voters = tk.Listbox(root, yscrollcommand=scrollbar.set)
    with open("names.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            if "Class: 7" in line:
                n += 1
                class_7_voters.insert(tk.END, line.strip())
    class_7_voters.pack(side=tk.LEFT, fill=tk.BOTH)
    scrollbar.config(command=class_7_voters.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    back_button = tk.Button(root, text="Back", command=show_all_votes)
    back_button.pack(pady=10)
    number_of_votes_from_class_7_label = tk.Label(root, text="Total Votes from Class 7 : " + str(n), font=("Arial", 12))
    number_of_votes_from_class_7_label.pack(pady=5)

def class_8_votes():
    clear_screen()
    class_8_label = tk.Label(root, text="Votes from Class 8", font=("Arial", 16, "bold"))
    class_8_label.pack()
    n = 0
    scrollbar = tk.Scrollbar(root)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    class_8_voters = tk.Listbox(root, yscrollcommand=scrollbar.set)
    with open("names.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            if "Class: 8" in line:
                n += 1
                class_8_voters.insert(tk.END, line.strip())
    class_8_voters.pack(side=tk.LEFT, fill=tk.BOTH)
    scrollbar.config(command=class_8_voters.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    back_button = tk.Button(root, text="Back", command=show_all_votes)
    back_button.pack(pady=10)
    number_of_votes_from_class_8_label = tk.Label(root, text="Total Votes from Class 8 : " + str(n), font=("Arial", 12))
    number_of_votes_from_class_8_label.pack(pady=5)

def class_9_votes():
    clear_screen()
    class_9_label = tk.Label(root, text="Votes from Class 9", font=("Arial", 16, "bold"))
    class_9_label.pack()
    n = 0
    scrollbar = tk.Scrollbar(root)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    class_9_voters = tk.Listbox(root, yscrollcommand=scrollbar.set)
    with open("names.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            if "Class: 9" in line:
                n += 1
                class_9_voters.insert(tk.END, line.strip())
    class_9_voters.pack(side=tk.LEFT, fill=tk.BOTH)
    scrollbar.config(command=class_9_voters.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    back_button = tk.Button(root, text="Back", command=show_all_votes)
    back_button.pack(pady=10)
    number_of_votes_from_class_9_label = tk.Label(root, text="Total Votes from Class 9 : " + str(n), font=("Arial", 12))
    number_of_votes_from_class_9_label.pack(pady=5)

def class_10_votes():   
    clear_screen()
    class_10_label = tk.Label(root, text="Votes from Class 10", font=("Arial", 16, "bold"))
    class_10_label.pack()
    n = 0
    scrollbar = tk.Scrollbar(root)
    class_10_voters =tk.Listbox(root, yscrollcommand=scrollbar.set)
    with open("names.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            if "Class: 10" in line:
                n += 1
                class_10_voters.insert(tk.END, line.strip())
    class_10_voters.pack(side=tk.LEFT, fill=tk.BOTH)
    scrollbar.config(command=class_10_voters.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    back_button = tk.Button(root, text="Back", command=show_all_votes)
    back_button.pack(pady=10)
    number_of_votes_from_class_10_label = tk.Label(root, text="Total Votes from Class 10 : " + str(n), font=("Arial", 12))
    number_of_votes_from_class_10_label.pack(pady=5)

def other_things():
    clear_screen()
    other_things_label = tk.Label(root, text="Other Things", font=("Arial", 16, "bold"))
    other_things_label.pack(pady=10)
    number_of_votes_button = tk.Button(root, text="Number of Votes", command=number_of_votes)
    number_of_votes_button.pack(pady=5)
    reset_EVM_button = tk.Button(root, text="Reset EVM", command=reset_EVM)
    reset_EVM_button.pack(pady=5)
    reset_password_button = tk.Button(root, text="Reset Password", command=reset_password)
    reset_password_button.pack(pady=5)
    back_button = tk.Button(root, text="Back", command=show_admin_menu)
    back_button.pack(pady=10)

def reset_password():
    clear_screen()
    reset_password_label = tk.Label(root, text="Reset Password", font=("Arial", 16, "bold"))
    reset_password_label.pack(pady=10)
    new_password_label = tk.Label(root, text="Enter New Password:", font=("Arial", 12))
    new_password_label.pack(pady=5)
    new_password_entry = tk.Entry(root)
    new_password_entry.pack(pady=5)
    confirm_button = tk.Button(root, text="Confirm", command=lambda: set_new_password(new_password_entry.get()))
    confirm_button.pack(pady=10)
    back_button = tk.Button(root, text="Back", command=other_things)
    back_button.pack()

def set_new_password(new_password):
    with open("qazwsx.txt", "w") as file:
        file.write(new_password)

def show_admin_menu():
    clear_screen()
    asking_label = tk.Label(root, text="Whose votes would you like to see?", font=("Arial", 12))
    asking_label.pack(pady=10)
    head_boy_button = tk.Button(root, text="Head Boy", command = head_boy)
    head_boy_button.pack()
    head_girl_button = tk.Button(root, text="Head girl", command = head_girl)
    head_girl_button.pack()
    sports_captain_button = tk.Button(root, text="Sports Captain", command = Vote_sports_captain)
    sports_captain_button.pack()
    house_captain_button = tk.Button(root, text="House Captain", command = house_captain)
    house_captain_button.pack()
    other_things_button = tk.Button(root, text="Other Things", command= other_things)
    other_things_button.pack(pady=5)
    exit_button = tk.Button(root, text="Exit", command=root.quit)
    exit_button.pack(pady=5)

def entry_button_click():
    password=open("qazwsx.txt", "r").read()
    password_enterd = password_entry.get()
    if password_enterd == password:
        show_admin_menu()
    else:
        error_label = tk.Label(root, text="Incorrect Password. Try Again.", font=("Arial", 10), fg="red")
        error_label.pack()
    if password_enterd == "":
        error_label = tk.Label(root, text="Password cannot be empty.", font=("Arial", 10), fg="red")
        error_label.pack()



# taking password input from user to access admin panel
password_label = tk.Label(root, text="Enter Password for Admin:")
password_label.pack(pady=10)
password_entry = tk.Entry(root, show="*")
password_entry.pack()
entry_button = tk.Button(root, text="Submit", command=entry_button_click)
entry_button.pack(pady=10)

root.mainloop()
from tkinter import Label, Button, Canvas, PhotoImage, Entry, Tk, END
from tkinter import messagebox
from random import randint, choice, shuffle
import pyperclip
import json


# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def password_generate():

    password_entry.delete(0, END)

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    letters = [choice(letters) for char in range(randint(8, 10))]
    symbols = [choice(symbols) for char in range(randint(2, 4))]
    numbers = [choice(numbers) for char in range(randint(2, 4))]

    password_list = letters + symbols + numbers
        
    shuffle(password_list)
    password = ''.join(password_list)

    password_entry.insert(0, f'{password}')
    pyperclip.copy(password)
 

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_info():
  
    if len(website_entry.get()) == 0 or len(password_entry.get()) == 0:
        messagebox.showwarning(title="Empty Field", message="Please don't leave empty fields.")
    else:

        new_data = {
            website_entry.get(): {
                'email': email_username_entry.get(),
                'password': password_entry.get()
            }
        }

        is_ok = messagebox.askokcancel(title=website_entry.get(), message=f'These are the details ->\n'
                            f'Email: {email_username_entry.get()}\nPassword: {password_entry.get()}')

        if is_ok:
            try:
                with open('passwords.json', 'r') as file:
                    try:
                        data = json.load(file)
                        
                    except json.decoder.JSONDecodeError:
                        data = {}

                    data.update(new_data)

            except FileNotFoundError:
                with open('passwords.json', 'w') as file:
            
                    json.dump(new_data, file, indent=4)

            else:
                with open('passwords.json', 'w') as file:
        
                    json.dump(data, file, indent=4)

            finally:
                website_entry.delete(0, END)
                password_entry.delete(0, END)

            # with open('passwords.json', 'w+') as file:
            #     json.dump(new_data, file, indent=4)

            # website_entry.delete(0, END)
            # password_entry.delete(0, END)

# ---------------------------- SEARCH ------------------------------- #

def search_info():
    
    if len(website_entry.get()) == 0:
        messagebox.showwarning(title="Empty Field", message="Please don't leave empty fields for website.")
    else:
        
        try:
            with open('passwords.json', 'r') as file:
           
                data = json.load(file)
            
        except FileNotFoundError:
            messagebox.showwarning(title="No Passwords File", message="Password File Does Not Exist.")

        else:
            website = website_entry.get()
            if website in data:
                email = data[website]['email']
                password = data[website]['password']
                messagebox.showinfo(title=f"{website}", message=f"Username/Email: {email}\nPassword: {password}")  
            else:
                messagebox.showwarning(title="Website Not Found", message="No password found for this website.")
                
        finally:
                website_entry.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50, bg='white')

# Set window size and center it on screen
window_width = 600
window_height = 500
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
center_x = int(screen_width/2 - window_width/2)
center_y = int(screen_height/2 - window_height/2)
window.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
window.resizable(False, False)

# Canvas with logo
canvas = Canvas(width=200, height=200, bg='white', highlightthickness=0)
photo_img = PhotoImage(file='logo.png')
canvas.create_image(100, 100, image=photo_img)
canvas.grid(row=0, column=1, columnspan=2, pady=20)

# Website row
website_label = Label(text="Website:", bg='white')
website_label.grid(row=1, column=0, sticky='E', padx=(0, 5), pady=5)

website_entry = Entry(width=35)
website_entry.grid(row=1, column=1, padx=(0, 5), pady=5)
website_entry.focus()

search_button = Button(text="Search", width=14, command=search_info)
search_button.grid(row=1, column=2, pady=5)

# Email/Username row
email_username_label = Label(text="Email/Username:", bg='white')
email_username_label.grid(row=2, column=0, sticky='E', padx=(0, 5), pady=5)

email_username_entry = Entry(width=53)
email_username_entry.grid(row=2, column=1, columnspan=2, pady=5)
email_username_entry.insert(0, 'adityasuresh@gmail.com')

# Password row
password_label = Label(text="Password:", bg='white')
password_label.grid(row=3, column=0, sticky='E', padx=(0, 5), pady=5)

password_entry = Entry(width=35)
password_entry.grid(row=3, column=1, padx=(0, 5), pady=5)

generate_button = Button(text="Generate Password", width=14, command=password_generate)
generate_button.grid(row=3, column=2, pady=5)

# Add button
add_button = Button(text="Add", width=46, command=save_info)
add_button.grid(row=4, column=1, columnspan=2, pady=10)




window.mainloop()
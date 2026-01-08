import tkinter as tk
from tkinter import messagebox
from tkinter.filedialog import asksaveasfilename
from PIL import Image, ImageTk  # Importing Pillow for image handling
import sqlite3
import datetime

# Connect to the SQLite database (create it if it doesn't exist)
def create_db():
    conn = sqlite3.connect('customers.db')
    cursor = conn.cursor()

    # Create the customers table if it doesn't exist
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    );
    ''')

    conn.commit()
    conn.close()

# Add a new customer to the database
def add_customer(customer_id, customer_name):
    try:
        conn = sqlite3.connect('customers.db')
        cursor = conn.cursor()

        cursor.execute('''
        INSERT INTO customers (id, name)
        VALUES (?, ?)
        ''', (customer_id, customer_name))

        conn.commit()
        conn.close()
        print("Customer added successfully")
    except Exception as e:
        print(f"Error: {e}")

# Get customer name from the database by customer ID
def get_customer_name(customer_id):
    try:
        conn = sqlite3.connect('customers.db')
        cursor = conn.cursor()

        cursor.execute('SELECT name FROM customers WHERE id = ?', (customer_id,))
        result = cursor.fetchone()

        conn.close()

        if result:
            return result[0]  # Return the customer name
        else:
            return None  # No customer found with this ID
    except Exception as e:
        print(f"Error: {e}")
        return None

# Admin login page
def admin_login_page():
    login_page.pack_forget()  # Hide login page
    admin_options_page.pack()  # Show admin options page

# Validate login credentials
def validate_login():
    entered_username = entry_username.get()
    entered_password = entry_password.get()
    
    # Hardcoded admin credentials (can be modified)
    admin_username = "admin"
    admin_password = "password123"

    if entered_username == admin_username and entered_password == admin_password:
        admin_login_page()  # Switch to admin options page
    else:
        messagebox.showerror("Login Error", "Invalid username or password. Please try again.")

# Show customer addition page
def add_new_customer():
    admin_options_page.pack_forget()  # Hide admin options page
    new_customer_page.pack()  # Show new customer page
    clear_fields('new_customer')  # Clear fields when moving to new customer page

# Show billing system page
def open_billing_system():
    admin_options_page.pack_forget()  # Hide admin options page
    billing_system_page.pack()  # Show billing system page
    clear_fields('billing_system')  # Clear fields when moving to billing page

# Function to generate the bill
def generate_bill():
    try:
        cust_no = int(entry_cust_no.get())
        cust_name = entry_cust_name.get()
        pet_animal = animal_type.get()
        time = time_of_day.get()
        liter = float(entry_liter.get())
        
        if pet_animal == 1:  # Cow
            if time == 'Morning':
                if liter >= 6:
                    fat = 5.0
                    SNF = 8.0
                    rate = 40.90
                else:
                    fat = 6.0
                    SNF = 9.0
                    rate = 40.90
            elif time == 'Evening':
                if liter >= 6:
                    fat = 5.0
                    SNF = 8.0
                    rate = 40.90
                else:
                    fat = 6.0
                    SNF = 9.0
                    rate = 40.90
        elif pet_animal == 2:  # Buffalo
            if time == 'Morning':
                if liter >= 6:
                    fat = 5.0
                    SNF = 8.0
                    rate = 53.25
                else:
                    fat = 6.0
                    SNF = 9.0
                    rate = 53.25
            elif time == 'Evening':
                if liter >= 6:
                    fat = 5.0
                    SNF = 8.0
                    rate = 53.25
                else:
                    fat = 6.0
                    SNF = 9.0
                    rate = 53.25

        total = liter * rate
        date = datetime.date.today()

        # Displaying the generated bill
        bill_text = f"""
        ************************ Your Bill **************************
        Date: {date}
        Customer Number: {cust_no}
        Customer Name: {cust_name}
        Time: {time}
        Animal: {'Cow' if pet_animal == 1 else 'Buffalo'}
        Liter: {liter}
        Fat: {fat}%
        SNF: {SNF}%
        Rate: {rate}
        Total Bill: {total}
        ************************ Thank You **************************
        """
        result_label.config(text=bill_text)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid inputs.")

# Function to save the bill as a file
def download_bill():
    try:
        # Get the text from the result label (generated bill)
        bill_text = result_label.cget("text")
        
        if bill_text.strip() == "":
            messagebox.showerror("No Bill", "Please generate the bill before downloading.")
            return
        
        # Ask the user for the location and name of the file
        file_path = asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        
        if file_path:
            with open(file_path, 'w') as file:
                file.write(bill_text)
            messagebox.showinfo("Bill Saved", f"Your bill has been saved to {file_path}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while saving the file: {str(e)}")

# Back to Admin Login Page
def go_back_to_admin_login():
    admin_options_page.pack_forget()  # Hide admin options page
    login_page.pack()  # Show login page
    clear_fields('login')  # Clear login fields

# Back to Admin Options Page from New Customer Page
def go_back_to_admin_options():
    new_customer_page.pack_forget()  # Hide new customer page
    admin_options_page.pack()  # Show admin options page
    clear_fields('new_customer')  # Clear new customer fields

# Back to Admin Options Page from Billing Page
def go_back_to_admin_from_billing():
    billing_system_page.pack_forget()  # Hide billing system page
    admin_options_page.pack()  # Show admin options page
    clear_fields('billing_system')  # Clear billing system fields

# Function to automatically fill in customer name when customer ID is entered
def auto_fill_customer_name(event):
    customer_id = entry_cust_no.get()
    if customer_id.isdigit():
        # Fetch the customer name from the database
        cust_name = get_customer_name(int(customer_id))
        if cust_name:
            entry_cust_name.config(state='normal')  # Enable the customer name field
            entry_cust_name.delete(0, tk.END)  # Clear the name field before setting new value
            entry_cust_name.insert(0, cust_name)  # Insert the customer name
            entry_cust_name.config(state='readonly')  # Disable the field to make it readonly
        else:
            entry_cust_name.config(state='normal')
            entry_cust_name.delete(0, tk.END)  # Clear the name field if customer ID is not found
            entry_cust_name.config(state='readonly')
            messagebox.showerror("Customer Not Found", f"No customer found with ID {customer_id}.")
    else:
        entry_cust_name.config(state='normal')
        entry_cust_name.delete(0, tk.END)  # Clear the name field if the input is not a valid number
        entry_cust_name.config(state='readonly')

# Function to clear the fields based on the page
def clear_fields(page):
    if page == 'login':
        entry_username.delete(0, tk.END)
        entry_password.delete(0, tk.END)
    elif page == 'new_customer':
        entry_new_cust_no.delete(0, tk.END)
        entry_new_cust_name.delete(0, tk.END)
    elif page == 'billing_system':
        entry_cust_no.delete(0, tk.END)
        entry_cust_name.config(state='normal')
        entry_cust_name.delete(0, tk.END)
        entry_cust_name.config(state='readonly')
        entry_liter.delete(0, tk.END)
        animal_type.set(0)
        time_of_day.set('')

# Create the main window
root = tk.Tk()
root.title("Dairy Billing System")
root.geometry("600x700")

# Load the background image using Pillow
bg_image_pil = Image.open("bg.jpg")  # Open the image file (use the correct path)
bg_image = ImageTk.PhotoImage(bg_image_pil)  # Convert the image to Tkinter-compatible format

# Create a label to display the image
background_label = tk.Label(root, image=bg_image)
background_label.place(relwidth=1, relheight=1)  # Stretch the background to fill the entire window

# Admin Login Page (Initial Page)
login_page = tk.Frame(root)
login_page.pack(padx=20, pady=20)

login_label = tk.Label(login_page, text="Admin Login", font=("Arial", 18, "bold"), bg="#f7f7f7")
login_label.grid(row=0, column=0, columnspan=2, pady=20)

label_username = tk.Label(login_page, text="Username:", font=("Arial", 12), bg="#f7f7f7")
label_username.grid(row=1, column=0, sticky="w", pady=5)
entry_username = tk.Entry(login_page, font=("Arial", 12))
entry_username.grid(row=1, column=1, pady=5)

label_password = tk.Label(login_page, text="Password:", font=("Arial", 12), bg="#f7f7f7")
label_password.grid(row=2, column=0, sticky="w", pady=5)
entry_password = tk.Entry(login_page, font=("Arial", 12), show="*")
entry_password.grid(row=2, column=1, pady=5)

login_button = tk.Button(login_page, text="Login", command=validate_login, font=("Arial", 14), bg="#005b96", fg="white", width=20)
login_button.grid(row=3, column=0, columnspan=2, pady=20)

# Admin Options Page (After login)
admin_options_page = tk.Frame(root)

admin_options_label = tk.Label(admin_options_page, text="Admin Options", font=("Arial", 18, "bold"), bg="#f7f7f7")
admin_options_label.grid(row=0, column=0, columnspan=2, pady=20)

add_customer_button = tk.Button(admin_options_page, text="Add New Customer", command=add_new_customer, font=("Arial", 14), bg="#005b96", fg="white", width=20)
add_customer_button.grid(row=1, column=0, columnspan=2, pady=10)

billing_system_button = tk.Button(admin_options_page, text="Proceed to Billing System", command=open_billing_system, font=("Arial", 14), bg="#005b96", fg="white", width=20)
billing_system_button.grid(row=2, column=0, columnspan=2, pady=10)

# Back Button to Admin Login
back_button_admin = tk.Button(admin_options_page, text="Back", command=go_back_to_admin_login, font=("Arial", 14), bg="#ff5733", fg="white", width=20)
back_button_admin.grid(row=3, column=0, columnspan=2, pady=10)

# New Customer Page
new_customer_page = tk.Frame(root)

new_customer_label = tk.Label(new_customer_page, text="Add New Customer", font=("Arial", 18, "bold"), bg="#f7f7f7")
new_customer_label.grid(row=0, column=0, columnspan=2, pady=20)

# Customer Info Entry Fields
label_new_cust_no = tk.Label(new_customer_page, text="Customer Number:", font=("Arial", 12), bg="#f7f7f7")
label_new_cust_no.grid(row=1, column=0, sticky="w", pady=5)
entry_new_cust_no = tk.Entry(new_customer_page, font=("Arial", 12), width=30)
entry_new_cust_no.grid(row=1, column=1, pady=5)

label_new_cust_name = tk.Label(new_customer_page, text="Customer Name:", font=("Arial", 12), bg="#f7f7f7")
label_new_cust_name.grid(row=2, column=0, sticky="w", pady=5)
entry_new_cust_name = tk.Entry(new_customer_page, font=("Arial", 12), width=30)
entry_new_cust_name.grid(row=2, column=1, pady=5)

submit_button = tk.Button(new_customer_page, text="Submit", command=go_back_to_admin_options, font=("Arial", 14), bg="#005b96", fg="white", width=20)
submit_button.grid(row=3, column=0, columnspan=2, pady=20)

# Back button to go back to admin options page
back_button_new_customer = tk.Button(new_customer_page, text="Back", command=go_back_to_admin_options, font=("Arial", 14), bg="#ff5733", fg="white", width=20)
back_button_new_customer.grid(row=4, column=0, columnspan=2, pady=10)

# Billing System Page
billing_system_page = tk.Frame(root)

# Customer info entry for billing
label_cust_no = tk.Label(billing_system_page, text="Customer Number:", font=("Arial", 12), bg="#f7f7f7")
label_cust_no.grid(row=0, column=0, sticky="w", pady=5)
entry_cust_no = tk.Entry(billing_system_page, font=("Arial", 12))
entry_cust_no.grid(row=0, column=1, pady=5)

# Bind the auto-fill function to the customer number input field
entry_cust_no.bind("<FocusOut>", auto_fill_customer_name)  # This will trigger when the user clicks away or presses Tab after entering the ID

label_cust_name = tk.Label(billing_system_page, text="Customer Name:", font=("Arial", 12), bg="#f7f7f7")
label_cust_name.grid(row=1, column=0, sticky="w", pady=5)
entry_cust_name = tk.Entry(billing_system_page, font=("Arial", 12))
entry_cust_name.grid(row=1, column=1, pady=5)

animal_type = tk.IntVar()
radio_cow = tk.Radiobutton(billing_system_page, text="Cow", variable=animal_type, value=1, font=("Arial", 12), bg="#f7f7f7")
radio_cow.grid(row=2, column=0, sticky="w", pady=5)
radio_buffalo = tk.Radiobutton(billing_system_page, text="Buffalo", variable=animal_type, value=2, font=("Arial", 12), bg="#f7f7f7")
radio_buffalo.grid(row=2, column=1, sticky="w", pady=5)

time_of_day = tk.StringVar()
radio_morning = tk.Radiobutton(billing_system_page, text="Morning", variable=time_of_day, value="Morning", font=("Arial", 12), bg="#f7f7f7")
radio_morning.grid(row=3, column=0, sticky="w", pady=5)
radio_evening = tk.Radiobutton(billing_system_page, text="Evening", variable=time_of_day, value="Evening", font=("Arial", 12), bg="#f7f7f7")
radio_evening.grid(row=3, column=1, sticky="w", pady=5)

label_liter = tk.Label(billing_system_page, text="Liters:", font=("Arial", 12), bg="#f7f7f7")
label_liter.grid(row=4, column=0, sticky="w", pady=5)
entry_liter = tk.Entry(billing_system_page, font=("Arial", 12))
entry_liter.grid(row=4, column=1, pady=5)

generate_button = tk.Button(billing_system_page, text="Generate Bill", command=generate_bill, font=("Arial", 14), bg="#005b96", fg="white", width=20)
generate_button.grid(row=5, column=0, columnspan=2, pady=20)

result_label = tk.Label(billing_system_page, text="", font=("Arial", 12), bg="#f7f7f7", justify="left")
result_label.grid(row=6, column=0, columnspan=2, pady=20)

download_button = tk.Button(billing_system_page, text="Download Bill", command=download_bill, font=("Arial", 14), bg="#005b96", fg="white", width=20)
download_button.grid(row=7, column=0, columnspan=2, pady=10)

# Back Button to Admin Options from Billing
back_button_billing = tk.Button(billing_system_page, text="Back", command=go_back_to_admin_from_billing, font=("Arial", 14), bg="#ff5733", fg="white", width=20)
back_button_billing.grid(row=8, column=0, columnspan=2, pady=10)

# Initialize the database and create the necessary table
create_db()

# Start the Tkinter main loop
root.mainloop()

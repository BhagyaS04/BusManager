from tkinter import *
from tkinter import messagebox
from tkinter import ttk

from os import truncate
import re
import mysql.connector as mys
# import sys
from datetime import date


conn = mys.connect(host='localhost', user='root', password='admin@B04', database='bus_reservation')
c1 = conn.cursor()
conn.autocommit = True


class BusTicketBooking:
    def __init__(self, root):

        self.bus_no = None
        self.no_of_seats = None

        table_1 = 'CREATE TABLE IF NOT EXISTS CUSTOMER_DETAILS (cust_name varchar(30), phone_no bigint primary key, age int, password varchar(20), email varchar(30))'
        table_2 = 'CREATE TABLE IF NOT EXISTS BUS_DETAILS (bus_no varchar(5) primary key, destination varchar(20), no_of_seats int, departure_time varchar(10),start_pt varchar(10))'
        table_3 = 'CREATE TABLE IF NOT EXISTS BOOKINGS (booking_no int auto_increment primary key, ph_no bigint, bus_no varchar(5), date_of_booking varchar(20), no_of_seats int, foreign key (ph_no) references CUSTOMER_DETAILS(phone_no), foreign key (bus_no) references BUS_DETAILS(bus_no))'

        c1.execute(table_1)
        c1.execute(table_2)
        c1.execute(table_3)

        
        #setting default 5 buses
        
        #insert_query = '''
        #    INSERT INTO bus_details (bus_no, start_pt, no_of_seats, departure_time, destination) 
        #   VALUES 
        #   (%s, %s, %s, %s, %s)
        #   '''

            # Values to be inserted
        #bus_details = [
        #('B101', 'CHN', 49, '17:00 hrs', 'TRV'),
        #('B102', 'BLR', 47, '18:00 hrs', 'TRV'),
        #('B103', 'TRV', 50, '17:30 hrs', 'BLR'),
        #('B104', 'COK', 43, '18:30 hrs', 'HYD'),
        #('B105', 'HYD', 47, '18:00 hrs', 'TRV')]

        #c1.executemany(insert_query, bus_details)
        

        self.today = date.today()
        self.d = self.today.strftime("%d/%m/%Y")

        # main window= root
        self.root = root
        self.root.title("Login")
        sw = root.winfo_screenwidth()
        sh = root.winfo_screenheight()
        winw = 500
        winh = 300
        x = (sw - winw) // 2
        y = (sh - winh) // 2
        self.root.geometry(f"{winw}x{winh}+{x}+{y}")
        self.root.resizable(False, False)

        self.root.config(bg="#0C4F4E")

        self.root.heading = Label(root, text="WELCOME", font=("times", "18", "bold"), bg="white", fg="#12302F",
                                  width=12, height=2)
        self.root.heading.place(x=150, y=15)

        self.root.admin_loginbtn = Button(root, text="Admin Login", bg="#6D9594", fg="black", font=("new", 16), bd=0,
                                          command=self.admin_login_pg)
        self.root.admin_loginbtn.place(x=50, y=110)

        self.root.user_loginbtn = Button(root, text="User Login", bg="#6D9594", fg="black", font=("new", 16), bd=0,
                                         command=self.user_login_pg)
        self.root.user_loginbtn.place(x=295, y=110)

        self.root.exit_btn = Button(root, text="Exit App", bg="#6D9594", fg="black", font=("new", 16), bd=0,
                                    command=self.main_pg_exit)
        self.root.exit_btn.place(x=190, y=220)

    # main window on exit button click

    def main_pg_exit(self):
        self.root.destroy()
        return

    # on admin-login btn click

    def admin_login_pg(self):
        messagebox.showinfo('Welcome', 'Successfully switched to Admin Login')
        self.alogin = Toplevel(root)  # admin window
        self.root.iconify()
        self.alogin.title("Admin Login Page")
        sw = self.alogin.winfo_screenwidth()
        sh = self.alogin.winfo_screenheight()
        winw = 500
        winh = 460
        x = (sw - winw) // 2
        y = (sh - winh) // 2
        self.alogin.geometry(f"{winw}x{winh}+{x}+{y}")
        self.alogin.resizable(False, False)
        self.alogin.config(bg="#0C4F4E")

        self.heading = Label(self.alogin, text=" ADMIN LOGIN ", font=("times", "18", "bold"), bg="white", fg="#12302F",
                             width=12, height=2)
        self.heading.place(x=150, y=15)

        self.key_entry = StringVar()
        self.key_label = Label(self.alogin, text="Enter Key", bg="#6D9594", fg="black", font=("new", 12, "bold"),
                               width=10, height=2)
        self.key_label.place(x=50, y=180)

        self.key_entry = Entry(self.alogin, bg="#6D9594", fg="black", font=("new", 12, "bold"), show="*")
        self.key_entry.place(x=170, y=180, width=200, height=43)

        self.login_btn = Button(self.alogin, text="Login", bg="#6D9594", fg="black", font=("new", 16), bd=0,
                                command=self.alogin_login_check)
        self.login_btn.place(x=200, y=240, width="80")

        self.backbtn_alogin = Button(self.alogin, text="Back", bg="#6D9594", fg="black", font=("new", 12), bd=0,
                                     command=self.on_back_alogin)
        self.backbtn_alogin.place(x=30, y=30)

    # admin window back btn on click
    def on_back_alogin(self):
        self.alogin.withdraw()
        self.root.deiconify()

    # admin window lof=gin btn on click
    def alogin_login_check(self):
        self.key_check = self.key_entry.get()

        if not self.key_check:
            messagebox.showwarning('Error', 'All fields are necessary\nPlease Enter Key')

        elif self.key_check != 'root123*':
            messagebox.showwarning('Invalid Key', 'Enter valid Key!')

        else:
            print('admin login success')

            # admin options window

            self.admin_op_pg = Toplevel(self.root)  
            self.alogin.destroy()
            self.admin_op_pg.title('Admin Operations')

            sw = self.admin_op_pg.winfo_screenwidth()
            sh = self.admin_op_pg.winfo_screenheight()
            winw = 600
            winh = 490
            x = (sw - winw) // 2
            y = (sh - winh) // 2
            self.admin_op_pg.geometry(f"{winw}x{winh}+{x}+{y}")
            self.admin_op_pg.resizable(False, False)

            self.admin_op_pg.configure(bg="#999999")


            self.add_bus_det_btn = Button(self.admin_op_pg, text="Add bus details", bg="#6D9594", fg="black",
                                          font=("Arial", 10, "bold"), width=50, height=5, command=self.add_bus_fn)
            self.add_bus_det_btn.place(x=90, y=50)

            self.del_bus_det = Button(self.admin_op_pg, text="Delete bus details", bg="#6D9594", fg="black",
                                      font=("Arial", 10, "bold"), width=50, height=5, command=self.del_bus_fn)
            self.del_bus_det.place(x=90, y=150)

            self.admin_logout = Button(self.admin_op_pg, text="LOGOUT", bg="#9c7677", fg="black",
                                       font=("Arial", 10, "bold"), width=25, height=5, bd=0,
                                       command=self.admin_logout_fn)
            self.admin_logout.place(x=190, y=290)

    # admin logout btn on click

    def admin_logout_fn(self):
        self.admin_op_pg.withdraw()
        self.root.deiconify()


    def user_login_pg(self):
        messagebox.showinfo('Welcome', 'Successfully switched to User Login')

        # user login window
        self.ulogin = Toplevel(self.root)  
        self.root.iconify()
        self.ulogin.title("User Login Page")
        sw = self.ulogin.winfo_screenwidth()
        sh = self.ulogin.winfo_screenheight()
        winw = 500
        winh = 460
        x = (sw - winw) // 2
        y = (sh - winh) // 2
        self.ulogin.geometry(f"{winw}x{winh}+{x}+{y}")
        self.ulogin.resizable(False, False)
        self.ulogin.config(bg="#0C4F4E")

        self.flag1_login_onenter = False
        self.flag2_login_onenter = False

        self.ph_entry = IntVar()
        self.pwd_entry = StringVar()

        self.heading = Label(self.ulogin, text="USER LOGIN", font=("times", "18", "bold"), bg="white", fg="#12302F",
                             width=12, height=2)
        self.heading.place(x=150, y=15)

        self.ph_label = Label(self.ulogin, text="PhoneNo.", bg="#6D9594", fg="black", font=("new", 12, "bold"),
                              width=10, height=2)
        self.ph_label.place(x=50, y=120)

        if self.ph_entry != 'PhoneNo.':
            self.ph_entry = Entry(self.ulogin, bg="#6D9594", fg="black", font=("new", 13), bd=0)
        self.ph_entry.insert(0, "PhoneNo.")
        self.ph_entry.bind("<FocusIn>", self.on_enter)
        self.ph_entry.place(x=170, y=120, width=200, height=43)

        self.pwd_label = Label(self.ulogin, text="Password", bg="#6D9594", fg="black", font=("new", 12, "bold"),
                               width=10, height=2)
        self.pwd_label.place(x=50, y=180)

        if self.pwd_entry != 'Password':
            self.pwd_entry = Entry(self.ulogin, bg="#6D9594", fg="black", font=("new", 13), bd=0, show="*")
        self.pwd_entry.insert(0, "Password")
        self.pwd_entry.bind("<FocusIn>", self.on_enter_pass)
        self.pwd_entry.place(x=170, y=180, width=200, height=43)
        
        self.show_password_var = BooleanVar()
        self.show_password_checkbox = Checkbutton(self.ulogin, text="Show Password", variable=self.show_password_var,
                                                  command=self.toggle_password_visibility)
        self.show_password_checkbox.place(x=50, y=250, width=180, height=40)
        self.show_password_checkbox.config(bg="#6D9594", fg="black", font=("montserrat", 11))

        self.login_ok = Button(self.ulogin, text="OK", bg="#6D9594", fg="black", font=("new", 16), bd=0,
                               command=self.login_ok_check)
        self.login_ok.place(x=200, y=380, width="80")

        self.new_account_label = Label(self.ulogin, text="New?", bg="#6D9594", fg="black", font=("Arial", 10, "bold"))
        self.new_account_label.place(x=50, y=320)

        self.create_new_account_text = Label(self.ulogin, text="Create a new account", bg="#6D9594", fg="black",
                                             font=("Arial", 10, "bold"), cursor="hand2")
        self.create_new_account_text.place(x=120, y=320)
        self.create_new_account_text.bind("<Button-1>", self.create_new_account)

        self.backbtn_ulogin = Button(self.ulogin, text="Back", bg="#6D9594", fg="black", font=("new", 12), bd=0,
                                     command=self.on_back_ulogin)
        self.backbtn_ulogin.place(x=30, y=30)

    # user login  back button on click
    def on_back_ulogin(self):
        self.ulogin.withdraw()
        self.root.deiconify()

    # user login create-new-acc btn on click
    def create_new_account(self, event):
        self.new_account_window = Toplevel(self.ulogin)  # create new acc window
        self.ulogin.withdraw()
        self.new_account_window.title("Create New Account")

        sw = self.new_account_window.winfo_screenwidth()
        sh = self.new_account_window.winfo_screenheight()
        winw = 600
        winh = 490
        x = (sw - winw) // 2
        y = (sh - winh) // 2
        self.new_account_window.geometry(f"{winw}x{winh}+{x}+{y}")
        self.new_account_window.resizable(False, False)

        self.new_account_window.configure(bg="#999999")

        self.name_entry = StringVar()
        self.age_entry = IntVar()
        self.email_entry = StringVar()
        self.phone_entry = IntVar()

        self.heading = Label(self.new_account_window, text="SIGN UP", font=("montserrat", "12", "bold"), bg="white",
                             fg="black", width=12, height=2)
        self.heading.place(x=220, y=15)

        # name
        self.name_label = Label(self.new_account_window, text="Name", bg="#6D9594", fg="black",
                                font=("Arial", 10, "bold"), width=10, height=2)
        self.name_label.place(x=50, y=100)

        self.name_entry = Entry(self.new_account_window, bg="#6D9594", fg="black", font=("Arial", 13), bd=0)
        self.name_entry.place(x=250, y=100, width=200, height=38)


        # age
        self.age_label = Label(self.new_account_window, text="Age", bg="#6D9594", fg="black", font=("new", 10, "bold"),
                               width=10, height=2)
        self.age_label.place(x=50, y=150)

        self.age_entry = Entry(self.new_account_window, bg="#6D9594", fg="#101616", font=("new", 13), bd=0)
        self.age_entry.place(x=250, y=150, width=200, height=38)


        # email
        self.email_label = Label(self.new_account_window, text="Email", bg="#6D9594", fg="black",
                                 font=("new", 10, "bold"), width=10, height=2)
        self.email_label.place(x=50, y=200)

        self.email_entry = Entry(self.new_account_window, bg="#6D9594", fg="#101616", font=("new", 13), bd=0)
        self.email_entry.place(x=250, y=200, width=200, height=38)

        # phone
        self.phone_label = Label(self.new_account_window, text="Phone", bg="#6D9594", fg="black",
                                 font=("new", 10, "bold"),
                                 width=10, height=2)
        self.phone_label.place(x=50, y=250)

        self.phone_entry = Entry(self.new_account_window, bg="#6D9594", fg="#101616", font=("new", 13), bd=0)
        self.phone_entry.place(x=250, y=250, width=200, height=38)


        # new pwd
        self.newpwd_label = Label(self.new_account_window, text="New Password", bg="#6D9594", fg="black",
                                  font=("new", 10, "bold"), width=15, height=2)
        self.newpwd_label.place(x=50, y=300)

        self.newpwd_entry = Entry(self.new_account_window, bg="#6D9594", fg="#101616", font=("new", 13), bd=0, show="*")
        self.newpwd_entry.place(x=250, y=300, width=200, height=38)


        # show pwd
        self.show_newpwd_var = BooleanVar()
        self.show_newpwd_checkbox = Checkbutton(self.new_account_window, text="Show Password",
                                                variable=self.show_newpwd_var,
                                                command=self.toggle_password_signup)
        self.show_newpwd_checkbox.place(x=225, y=340, width=180, height=20)
        self.show_newpwd_checkbox.config(bg="#999999", fg="black", font=("montserrat", 11))

        self.create_account_button = Button(self.new_account_window, text="Create Account", bg="#6D9594", fg="white",
                                            font=("Arial", 10, "bold"), command=self.signup_create_btn_check)
        self.create_account_button.place(x=200, y=400)

        self.signup_back = Button(self.new_account_window, text="Back", bg="#6D9594", fg="white",
                                  font=("Arial", 10, "bold"), command=self.signup_onback_btn)
        self.signup_back.place(x=30, y=30)

    # signup win on back btn click
    def signup_onback_btn(self):
        self.new_account_window.withdraw()
        self.ulogin.deiconify()

    # user login window on enter phone no. entry event
    def on_enter(self, event):
        self.flag1_login_onenter = True
        if self.ph_entry.get() == "PhoneNo.":
            self.ph_entry.delete(0, END)

    # user login window on enter pwd entry event
    def on_enter_pass(self, event):
        self.flag2_login_onenter = True
        if self.pwd_entry.get() == 'Password':
            self.pwd_entry.delete(0, END)

    # toggling password user login pg
    def toggle_password_visibility(self):
        self.pwd_entry.config(show="" if self.show_password_var.get() else "*")

    # toggle pwd in signup wim
    def toggle_password_signup(self):
        self.newpwd_entry.config(show="" if self.show_newpwd_var.get() else "*")

    #validate email
    def validate_email(self, email):
        # Regex pattern for validating an email
        pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
        return re.fullmatch(pattern, email) is not None

    #validate ph no
    def validate_phone_number(self, phone_number):
        # Ensure phone number consists of 10 digits and contains no alphabets or special characters
        if re.fullmatch(r'^\d{10}$', phone_number):
            return True
        return False

    #validate pwd
    def validate_password(self, password):

        if len(password)< 8:
            return "Password must be at least 8 characters long."
        
        if len(password)>20:
            return "Password must be maximum 20 characters long"
        
        if not re.search(r"[A-Z]", password):
            return "Password must contain at least one uppercase letter."
        
        if not re.search(r"[a-z]", password):
            return "Password must contain at least one lowercase letter."
        
        if not re.search(r"\d", password):
            return "Password must contain at least one digit."
        
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            return "Password must contain at least one special character."
        
        return None

    # create new acc btn on click
    def signup_create_btn_check(self):
        pwd = self.newpwd_entry.get()
        name = self.name_entry.get()
        age = self.age_entry.get()
        email = self.email_entry.get()
        phone = self.phone_entry.get()

        if not name or not age or not email or not phone or not pwd:
            messagebox.showwarning("Error", "Incomplete information \n\nAll fields are necessary")
            self.new_account_window.focus_set()

        else:
            if not self.validate_email(email):
                messagebox.showwarning("Invalid Input", "Please enter a valid email address.")
                return

            if not self.validate_phone_number(phone):
                messagebox.showwarning("Invalid Input", "Please enter a valid phone number.")
                return

            q = 'select phone_no from customer_details'
            c1.execute(q)
            res = c1.fetchall()

            phs = []
            for ph_i in res:
                phs.append(ph_i[0])
            
            #print(phs)

            # acc alr exist condition

            if int(phone) in phs:  
                messagebox.showwarning('Notice', 'Account already exits!\nPlease Login or use another Phone(username)')
                return

            validation_pwd_signup=self.validate_password(pwd)

            if validation_pwd_signup:  
                messagebox.showwarning('Error', validation_pwd_signup)
                self.new_account_window.deiconify()

            else:
                messagebox.showinfo("Success", "Account created successfully!\nLogin to continue")

                self.name = self.name_entry.get()
                self.ph_no = self.phone_entry.get()
                self.age = self.age_entry.get()
                self.password = self.newpwd_entry.get()
                self.gmail=self.email_entry.get()

                # updating db
                input_str = "INSERT INTO CUSTOMER_DETAILS VALUES (%s,%s,%s,%s,%s)"
                val = (self.name, self.ph_no, self.age, self.password, self.gmail)
                c1.execute(input_str, val)

                self.new_account_window.destroy()
                self.ulogin.deiconify()

    
    # user login btn on click

    def login_ok_check(self):
        ph = self.ph_entry.get()
        pwd = self.pwd_entry.get()
        f1 = self.flag1_login_onenter
        f2 = self.flag2_login_onenter

        if not ph or not pwd or not f1 or not f2:
            messagebox.showwarning("Error!", "Incomplete information \n\nAll fields are necessary!")
            return

        else:

            self.check_phone = self.ph_entry.get()
            self.check_pass = self.pwd_entry.get()

            q1 = ('SELECT password FROM CUSTOMER_DETAILS WHERE phone_no= %s', (self.check_phone,))
            c1.execute(*q1)
            res1 = c1.fetchall()

            if not res1:
                messagebox.showerror('Error', 'Account does not exist!\nPlease create one')
                self.ulogin.deiconify()
                # self.create_new_account()

            if res1 and res1[0][0] != self.check_pass:
                messagebox.showerror('Invalid Credentials', 'Please enter correct username/password')


            else:
                q = 'SELECT cust_name FROM CUSTOMER_DETAILS WHERE phone_no = %s AND password = %s'
                val = (self.check_phone, self.check_pass)
                c1.execute(q, val)
                result = c1.fetchall()

                if (result):
                    messagebox.showinfo("Success", f"Login successful!\nWelcome {result[0][0]}! ")

                    self.reservation_window = Toplevel(self.root)  # main bus reservation win
                    self.ulogin.destroy()
                    self.reservation_window.title("Main Menu")

                    sw = self.reservation_window.winfo_screenwidth()
                    sh = self.reservation_window.winfo_screenheight()
                    winw = 600
                    winh = 525
                    x = (sw - winw) // 2
                    y = (sh - winh) // 2
                    self.reservation_window.geometry(f"{winw}x{winh}+{x}+{y}")
                    self.reservation_window.resizable(False, False)

                    self.reservation_window.resizable(0, 0)
                    self.reservation_window.configure(bg="grey")

                    self.view_available_bus = Button(self.reservation_window, text="View Available Buses", bg="#6D9594",
                                                     fg="black", font=("Arial", 10, "bold"), width=50, height=5,
                                                     command=self.display_available_buses)
                    self.view_available_bus.place(x=90, y=50)
                    self.book_new_ticket = Button(self.reservation_window, text="Book New Ticket", bg="#6D9594",
                                                  fg="black", font=("Arial", 10, "bold"), width=50, height=5,
                                                  command=self.book_ticket)
                    self.book_new_ticket.place(x=90, y=150)
                    self.view_your_bookings = Button(self.reservation_window, text="View Your Bookings", bg="#6D9594",
                                                     fg="black", font=("Arial", 10, "bold"), width=50, height=5, command=self.show_book)
                    self.view_your_bookings.place(x=90, y=250)

                    self.logout_btn = Button(self.reservation_window, text="LOGOUT", bg="#9c7677", fg="black",
                                             font=("Arial", 10, "bold"), width=25, height=3, bd=0,
                                             command=self.logout_fn)
                    self.logout_btn.place(x=190, y=390)


    # available buses btn on click

    def book_ticket(self):
        self.book_win = Toplevel(self.reservation_window)
        self.book_win.title("Book Tickets")
        #self.book_win.geometry("450x450")
        self.book_win.config(bg="#0C4F4E")

        width = 450
        height = 450
        screen_width = self.book_win.winfo_screenwidth()
        screen_height = self.book_win.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.book_win.geometry(f'{width}x{height}+{x}+{y}')


        Label(self.book_win, text="BUS TICKET BOOKING", font=("new", 18, "bold"), bg="white", fg="#12302F").place(x=80,
                                                                                                                  y=10)

        # Bus number dropdown
        self.chosen_bus_label = Label(self.book_win, text="Bus Number", font=("montserrat", 10, "bold"), bg="white",
                                      fg="black", width=10).place(x=50, y=80)

        self.var_bus_no = StringVar()

        bus_nos = self.fetch_bus_numbers()

        self.bus_no_box = ttk.Combobox(self.book_win, values=bus_nos, textvariable=self.var_bus_no, height=5)
        self.bus_no_box.place(x=270, y=80)

        # How many seats needed
        self.seat_need_label = Label(self.book_win, text="How many seats?", font=("montserrat", 10, "bold"),
                                     width=14).place(x=50, y=130)

        self.seats_to_book_entry = Entry(self.book_win, width=9)
        self.seats_to_book_entry.place(x=270, y=130)

        
        # Check availability button
        self.check_availability_btn = Button(self.book_win, text="Check Availability", command=self.check_availability)
        self.check_availability_btn.place(x=140, y=240)
        # confirm booking


    # checking if req no. of seats in req bus is available

    def check_availability(self):
        # Update bus choice and number of seats from user input
        self.bus_choice = self.var_bus_no.get()
        self.no_of_seats = self.seats_to_book_entry.get()

        # Check if all fields are filled
        if not self.bus_choice or not self.no_of_seats:
            messagebox.showwarning("Error", "All fields are necessary!")
            self.book_win.focus_set()
            return

        try:
            self.no_of_seats = int(self.no_of_seats)
        except ValueError:
            messagebox.showwarning("Error", "Please enter a valid number for seats!")
            self.book_win.focus_set()
            return

        # Fetch seat availability from the database
        q = 'SELECT * FROM BUS_DETAILS WHERE bus_no = %s AND no_of_seats > 0'
        val = (self.bus_choice,)
        c1.execute(q, val)
        self.res = c1.fetchall()

        # printing fetched data
        #print("Fetched data:", self.res)

        if not self.res:
            messagebox.showwarning("Seat Unavailable",
                                   f"No seats available for bus number {self.bus_choice}. Please choose another bus.")
            self.book_win.focus_set()
            return

        #no of available seats
        self.seats_available= self.res[0][2]

        if self.no_of_seats <= self.seats_available:

            messagebox.showinfo("Success", "Seats Available!")
            self.book_win.focus_set()

            self.confirm_button = Button(self.book_win, text="Confirm Seats", command=self.confirm_seats)
            self.confirm_button.place(x=140, y=280)
        else:
            message = f"No seats available for bus number {self.bus_choice}.\nPlease choose another bus."
            messagebox.showwarning("Seat Unavailable", message)
            self.book_win.focus_set()

    # confirm seats fn
    def confirm_seats(self):
        q1 = 'INSERT INTO BOOKINGS (ph_no, bus_no, date_of_booking, no_of_seats) VALUES (%s, %s, %s, %s)'
        q2 = 'UPDATE BUS_DETAILS SET no_of_seats = %s WHERE bus_no = %s'

        ph_entry = self.check_phone

        val1 = (ph_entry, self.bus_choice, str(self.d), self.no_of_seats)
        val2 = (self.seats_available - self.no_of_seats, self.bus_choice)
        c1.execute(q1, val1)
        c1.execute(q2, val2)

        messagebox.showinfo("Success!", "Seats confirmed! Thank you for booking.")
        self.book_win.destroy()
        self.reservation_window.focus_set()

    #curr avail buses fn
    def display_available_buses(self):

        query = "SELECT bus_no, start_pt, destination, departure_time FROM bus_details"
        c1.execute(query)
        available_buses = c1.fetchall()

        available_buses_window = Toplevel(self.root)
        available_buses_window.title("Available Buses")

        window_width = 800
        window_height = 400

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        center_x = int(screen_width / 2 - window_width / 2)
        center_y = int(screen_height / 2 - window_height / 2)

        available_buses_window.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

        # Treeview widget
        tree = ttk.Treeview(
            available_buses_window,
            columns=("Bus Number", "Start Point", "Destination", "Departure Time"),
            height=15,
            show="headings"
        )
        tree.pack(fill=BOTH, expand=True)

        # columns
        column_definitions = {
            "Bus Number": "Bus Number",
            "Start Point": "Start Point",
            "Destination": "Destination",
            "Departure Time": "Departure Time"
        }

        for col, heading in column_definitions.items():
            tree.heading(col, text=heading)
            tree.column(col, width=150, anchor=CENTER)

        
        for bus in available_buses:
            tree.insert("", "end", values=bus)

        
    #admin add bus fn

    def add_bus_fn(self):
        self.add_bus_window = Toplevel(self.admin_op_pg)
        self.admin_op_pg.withdraw()
        self.add_bus_window.title("Add Bus Details")

        sw = self.add_bus_window.winfo_screenwidth()
        sh = self.add_bus_window.winfo_screenheight()
        winw = 600
        winh = 500
        x = (sw - winw) // 2
        y = (sh - winh) // 2
        self.add_bus_window.geometry(f"{winw}x{winh}+{x}+{y}")
        self.add_bus_window.resizable(False, False)
        self.add_bus_window.configure(bg="#999999")

        self.bus_no = StringVar()
        self.start_pt = StringVar()
        self.destination = StringVar()
        self.no_of_seats = IntVar()
        self.departure_time = StringVar()

        Label(self.add_bus_window, text="Add Bus Details", font=("times", 18, "bold"), bg="white", fg="#12302F",
              width=20, height=2).place(x=160, y=15)
        

        Label(self.add_bus_window, text="Bus No.", bg="#6D9594", fg="black", font=("Arial", 12), width=10,
              height=2).place(x=50, y=100)
        
        Entry(self.add_bus_window, textvariable=self.bus_no, bg="#6D9594", fg="black", font=("Arial", 13), bd=0).place(
            x=200, y=100, width=200, height=40)


        Label(self.add_bus_window, text="Start Point", bg="#6D9594", fg="black", font=("Arial", 12), width=10,
              height=2).place(x=50, y=150)
        
        Entry(self.add_bus_window, textvariable=self.start_pt, bg="#6D9594", fg="black", font=("Arial", 13),
              bd=0).place(x=200, y=150, width=200, height=40)


        Label(self.add_bus_window, text="Destination", bg="#6D9594", fg="black", font=("Arial", 12), width=10,
              height=2).place(x=50, y=200)
        
        Entry(self.add_bus_window, textvariable=self.destination, bg="#6D9594", fg="black", font=("Arial", 13),
              bd=0).place(x=200, y=200, width=200, height=40)


        Label(self.add_bus_window, text="No. of Seats", bg="#6D9594", fg="black", font=("Arial", 12), width=10,
              height=2).place(x=50, y=250)
        
        Entry(self.add_bus_window, textvariable=self.no_of_seats, bg="#6D9594", fg="black", font=("Arial", 13),
              bd=0).place(x=200, y=250, width=200, height=40)


        Label(self.add_bus_window, text="Departure Time", bg="#6D9594", fg="black", font=("Arial", 12), width=15,
              height=2).place(x=50, y=300)
        
        Entry(self.add_bus_window, textvariable=self.departure_time, bg="#6D9594", fg="black", font=("Arial", 13),
              bd=0).place(x=200, y=300, width=200, height=40)


        Button(self.add_bus_window, text="Add Bus", bg="#6D9594", fg="white", font=("Arial", 12),
               command=self.add_bus_to_db).place(x=250, y=370)
        
        Button(self.add_bus_window, text="Back", bg="#6D9594", fg="white", font=("Arial", 12),
               command=self.add_bus_back).place(x=50, y=30)

    #update add bus in db
    def add_bus_to_db(self):
        bus_no = self.bus_no.get()
        start_pt = self.start_pt.get()
        destination = self.destination.get()
        no_of_seats = self.no_of_seats.get()
        departure_time = self.departure_time.get()

        if not bus_no or not start_pt or not destination or not no_of_seats or not departure_time:
            messagebox.showwarning("Error", "Incomplete information \n\nAll fields are necessary")
        else:
            query = "INSERT INTO BUS_DETAILS (bus_no, start_pt, destination, no_of_seats, departure_time) VALUES (%s, %s, %s, %s, %s)"
            values = (bus_no, start_pt, destination, no_of_seats, departure_time)
            c1.execute(query, values)
            messagebox.showinfo("Success", "Bus added successfully!")
            self.add_bus_back()

    #add bus back btn click
    def add_bus_back(self):
        self.add_bus_window.destroy()
        self.admin_op_pg.deiconify()

    #admin del bus det fn
    def del_bus_fn(self):
        self.del_bus_window = Toplevel(self.admin_op_pg)
        self.admin_op_pg.withdraw()
        self.del_bus_window.title("Delete Bus Details")

        sw = self.del_bus_window.winfo_screenwidth()
        sh = self.del_bus_window.winfo_screenheight()
        winw = 600
        winh = 300
        x = (sw - winw) // 2
        y = (sh - winh) // 2
        self.del_bus_window.geometry(f"{winw}x{winh}+{x}+{y}")
        self.del_bus_window.resizable(False, False)
        self.del_bus_window.configure(bg="#999999")

        self.del_bus_no = StringVar()

        Label(self.del_bus_window, text="Delete Bus Details", font=("times", 18, "bold"), bg="white", fg="#12302F",
              width=20, height=2).place(x=170, y=15)


        Label(self.del_bus_window, text="Bus No.", bg="#6D9594", fg="black", font=("Arial", 12), width=10,
              height=2).place(x=50, y=100)
        
        Entry(self.del_bus_window, textvariable=self.del_bus_no, bg="#6D9594", fg="black", font=("Arial", 13),
              bd=0).place(x=200, y=100, width=200, height=40)


        Button(self.del_bus_window, text="Delete Bus", bg="#6D9594", fg="white", font=("Arial", 12),
               command=self.del_bus_from_db).place(x=250, y=180)
        
        Button(self.del_bus_window, text="Back", bg="#6D9594", fg="white", font=("Arial", 12),
               command=self.del_bus_back).place(x=50, y=30)

    #update db- del bus det
    def del_bus_from_db(self):
        bus_no = self.del_bus_no.get()

        if not bus_no:
            messagebox.showwarning("Error", "Bus No. is required")
        else:
            query = "DELETE FROM BUS_DETAILS WHERE bus_no = %s"
            values = (bus_no,)
            c1.execute(query, values)
            if c1.rowcount == 0:
                messagebox.showerror("Error", "Bus No. does not exist")
            else:
                messagebox.showinfo("Success", "Bus deleted successfully!")
                self.del_bus_back()

    #del bus pg back btn on click
    def del_bus_back(self):
        self.del_bus_window.destroy()
        self.admin_op_pg.deiconify()

    #view your bookings btn on click 
    def show_book(self):
        query1 = ("SELECT booking_no,bus_no,date_of_booking,no_of_seats FROM bookings WHERE ph_no=%s", (self.check_phone,))
        c1.execute(*query1)
        showbook = c1.fetchall()

        showbook_window = Toplevel(self.root)
        showbook_window.title("Your Bookings")

        window_width = 600
        window_height = 400

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        center_x = int(screen_width / 2 - window_width / 2)
        center_y = int(screen_height / 2 - window_height / 2)

        showbook_window.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

        # Treeview widget
        tree = ttk.Treeview(
            showbook_window,
            columns=("Booking Number", "Bus Number", "Date of booking", "Seats"),
            height=15,
            show="headings"
        )
        tree.pack(fill=BOTH, expand=True)

        # columns
        column_definitions = {
            "Booking Number": "Booking Number",
            "Bus Number": "Bus Number",
            "Date of booking": "Date of booking",
            "Seats": "Seats"
        }

        for col, heading in column_definitions.items():
            tree.heading(col, text=heading)
            tree.column(col, width=150, anchor=CENTER)

        for booking in showbook:
            tree.insert("", "end", values=booking)

    
    # user logout btn on click
    def logout_fn(self):

        yesno = messagebox.askyesno('Sure?', 'Are you sure you want to logout?')
        if yesno:
            self.reservation_window.destroy()

            # replacing root window to logout window

            self.root.heading.destroy()
            self.root.admin_loginbtn.destroy()
            self.root.user_loginbtn.destroy()

            self.root.deiconify()

            self.root.title("Logout")
            self.root.geometry("525x150")
            self.root.config(bg="#6D9594")
            self.root.logout_label1 = Label(self.root, text="Logged out successfully",
                                            font=("montserrat", "12", "bold"), bg="#6D9594", fg="black", width=50,
                                            height=2)
            self.root.logout_label1.place(x=1, y=20)

            self.root.logout_label2 = Label(self.root, text="Happy journey!", font=("montserrat", "11", "bold"),
                                            bg="#6D9594", fg="black", width=25, height=2)
            self.root.logout_label2.place(x=140, y=50)


    #fn to fetch bus nos for combo box
    def fetch_bus_numbers(self):
        query = "SELECT bus_no FROM bus_details"
        c1.execute(query)
        bus_numbers = c1.fetchall()
        
        bus_nos = [bus[0] for bus in bus_numbers]
        return bus_nos
    

root = Tk()
app = BusTicketBooking(root)
root.mainloop()
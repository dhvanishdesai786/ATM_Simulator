import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk  # install pillow with pip: pip install pillow
import mysql.connector as m
import datetime
lst=[]
connection=m.connect(host='localhost',user='root',password='',autocommit=True,database='atm',charset='utf8',auth_plugin='mysql_native_password') #PUT YOUR MYSQL PASSWORD IN THE PASSWORD FIELD
if connection.is_connected()==False:
    print("Error")
else:
    print('success')
cursor = connection.cursor(buffered=True)
cursor.execute('create table if not exists Transaction(Username char(100),Password char(100),CVV char(100),Date_Time varchar(100))')
cursor.execute('create table if not exists Transactions(Username char(100),Password char(100),CVV char(100),Withdraw char(100),Deposit char(100),Balance char(100),TransactionDetail char(100),Date_Time varchar(100))')
 
class FirstPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
 
        load = Image.open(r"C:\Users\Hp\Desktop\Python\atm.png")
        photo = ImageTk.PhotoImage(load)
        label = tk.Label(self, image=photo)
        label.image = photo
        label.place(x=0, y=0)
 
        border = tk.LabelFrame(self, text='Login', bg='ivory', bd=10, font=("Arial", 20))
        border.place(x=150,y=150)
 
        Label1 = tk.Label(self, text="Username",font=("Arial Bold", 15), bg='ivory')
        Label1.place(x=650, y=250)
        Txt1 = tk.Entry(self, width=30, bd=5)
        Txt1.place(x=775, y=250)
        #To save the username
        user=Txt1.get()
        
 
        Label2 = tk.Label(self, text="Password",font=("Arial Bold", 15), bg='ivory')
        Label2.place(x=650, y=300)
        TXT2 = tk.Entry(self, width=30, show='*', bd=5)
        TXT2.place(x=775, y=300)
        #To save the password
        password=TXT2.get()

        label = tk.Label(self,text='CVV',font=("Arial Bold",15),bg='ivory')
        label.place(x=650,y=350)
        TXT3=tk.Entry(self, width=30,show='*', bd=5)
        TXT3.place(x=775, y=350)
        #To save the cvv
        cvv=TXT3.get()

        self.user=user
        self.password=password
        self.cvv=cvv
 
        def verify():
            global lst
            try:
                with open(r"C:\Users\Hp\Desktop\Python\credential.txt", "r") as f:
                    info = f.readlines()
                    i = 0
                    for e in info:
                        print(e)
                        u, p, s = e.split(",")
                        if u.strip() == Txt1.get() and p.strip() == TXT2.get() and s.strip()== TXT3.get():
                            user=u.strip()
                            password=p.strip()
                            cvv=s.strip()
                            lst.append(user)
                            lst.append(password)
                            lst.append(cvv)
                            print(lst)
                            now = datetime.datetime.now(datetime.UTC)
                            cursor.execute('insert into Transaction(Username,Password,CVV,Date_Time)values("{}","{}","{}","{}")'.format(user,password,cvv,now.strftime('%Y-%m-%d %H:%M:%S')))
                            controller.show_frame(SecondPage)
                            i = 1
                            break
                    if i == 0:
                        messagebox.showinfo("Error", "Please provide correct username and password!!")
            except:
                messagebox.showinfo("Error", "Please provide correct username and password!!")
 
        BTN1 = tk.Button(self, text="Login",font=("Arial", 15), command=verify)
        BTN1.place(x=850, y=400)
 
        def register():
            window = tk.Tk()
            window.resizable(0, 0)
            window.configure(bg="deep sky blue")
            window.title("Register")
            
            Label1 = tk.Label(window, text="Username:", font=("Arial", 15), bg="deep sky blue")
            Label1.place(x=10, y=10)
            txt1 = tk.Entry(window, width=30, bd=5)
            txt1.place(x=200, y=10)
 
            lbl2 = tk.Label(window, text="Password:", font=("Arial", 15), bg="deep sky blue")
            lbl2.place(x=10, y=60)
            txt2 = tk.Entry(window, width=30, show="*", bd=5)
            txt2.place(x=200, y=60)
 
            lbl3 = tk.Label(window, text="Confirm Password:",font=("Arial", 15), bg="deep sky blue")
            lbl3.place(x=10, y=110)
            txt3 = tk.Entry(window, width=30, show="*", bd=5)
            txt3.place(x=200, y=110)

            lbl4 = tk.Label(window, text='CVV:',font=('Arial',15), bg="deep sky blue")
            lbl4.place(x=10, y=160)
            txt4 = tk.Entry(window, width=30, show='*', bd=5)
            txt4.place(x=200, y=160)
 
            def check():
                if txt1.get() != "" or txt2.get() != "" or txt3.get() != "":
                    if txt2.get() == txt3.get():
                        with open(r"C:\Users\Hp\Desktop\Python\credential.txt", "a") as f:
                            f.write(txt1.get()+","+txt2.get()+","+txt4.get()+"\n")
                            messagebox.showinfo("Welcome", "You are registered successfully!!")
                    else:
                        messagebox.showinfo("Error", "Your password didn't get match!!")
                else:
                    messagebox.showinfo(
                        "Error", "Please fill the complete field!!")
            def close():
                window.destroy()
 
            btn1 = tk.Button(window, text="Sign in", font=(
                "Arial", 15), bg="#ffc22a", command=lambda :[check(),close()])
            btn1.place(x=170, y=210)
 
            window.geometry("500x300")
            window.mainloop()
 
        BTN2 = tk.Button(self, text="Register", bg="dark orange",font=("Arial", 15), command=register)
        BTN2.place(x=850, y=20)

class SecondPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
 
        load = Image.open(r"C:\Users\Hp\Desktop\Python\atm.png")
        photo = ImageTk.PhotoImage(load)
        label = tk.Label(self, image=photo)
        label.image = photo
        label.place(x=0, y=0)
 
        Button = tk.Button(self, text='Withdraw', font=("Arial", 15), command=lambda: [controller.show_frame(FourthPage)])
        Button.place(x=650, y=250)
 
        Button = tk.Button(self, text="Deposit", font=("Arial", 15), command=lambda: controller.show_frame(FifthPage))
        Button.place(x=650, y=350)

        Button = tk.Button(self, text='Mini Statement', font=("Arial", 15), command=lambda: controller.show_frame(SixthPage))
        Button.place(x=650,y=450) 

        Button=tk.Button(self,text="Exit",font=("Arial",15),command=lambda: controller.show_frame(EightPage))
        Button.place(x=650,y=550)

        Button=tk.Button(self,text='Safety guidelines',font=('Arial',10),command=lambda: controller.show_frame(NinthPage))
        Button.place(x=1000,y=10)

        Button=tk.Button(self,text='Help',font=('Arial',10),command=lambda: controller.show_frame(TenthPage))
        Button.place(x=1200,y=10)
  
class ThirdPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
 
        self.configure(bg='Tomato')
 
        Label = tk.Label(self, text="Store some content related to your \n project or what your application made for. \n All the best!!",bg="orange", font=("Arial Bold", 25))
        Label.place(x=40, y=150)
 
        Button = tk.Button(self, text="Home", font=("Arial", 15), command=lambda: controller.show_frame(FirstPage))
        Button.place(x=650, y=450)
 
        Button = tk.Button(self, text="Back", font=("Arial", 15), command=lambda: controller.show_frame(SecondPage))
        Button.place(x=100, y=450)

Rem=0
withdraw=0
deposit=0
Detail=''

class FourthPage(tk.Frame):
    global Rem,withdraw,Detail
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        balance_label = tk.Label(self, text=f"Balance: ₹{Rem}",font=("Arial",15))
        balance_label.place(x=550,y=50)

        amount_label = tk.Label(self, text="Enter amount to withdraw:",font=('Arial',15))
        amount_label.place(x=300,y=200)

        
        withdraw_entry = tk.Entry(self)
        withdraw_entry.place(x=700,y=205,width=250,height=30)

        #To get the amount withdrawn
        withdraw=withdraw_entry.get()


        def confirm_withdraw():
            global Rem,Detail,withdraw
            try:
                amount = int(withdraw_entry.get())
                withdraw=str(amount)
                if amount > 0 and amount <= Rem:
                    Rem-=amount
                    balance_label.config(text=f"Balance: ₹{Rem}")
                    self.update()
                    withdraw_entry.delete(0, tk.END)
                    Detail='Successful'
                else:
                    tk.messagebox.showerror("Error", "Invalid amount or insufficient balance.")
                    Detail='Unsuccessful'
                now = datetime.datetime.now(datetime.UTC)
                cursor.execute('insert into Transactions(Username,Password,CVV,Withdraw,Deposit,Balance,TransactionDetail,Date_Time)values("{}","{}","{}","{}","{}","{}","{}","{}")'.format(lst[0],lst[1],lst[2],withdraw,"0",Rem,Detail,now.strftime('%Y-%m-%d %H:%M:%S')))
            except ValueError:
                tk.messagebox.showerror("Error", "Please enter a valid amount.")
        confirm_button = tk.Button(self, text="Confirm", command=lambda: confirm_withdraw())
        confirm_button.place(x=600,y=280)
        cancel_button=tk.Button(self,text="Cancel",command=lambda: controller.show_frame(SeventhPage))
        cancel_button.place(x=700,y=280)
        

class FifthPage(tk.Frame):
    global Rem,deposit,Detail
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        balance_label = tk.Label(self, text=f"Balance: ₹{Rem}",font=("Arial",15))
        balance_label.place(x=550,y=50)

        amount_label = tk.Label(self, text="Enter amount to deposit:",font=('Arial',15))
        amount_label.place(x=300,y=200)

        deposit_entry = tk.Entry(self)
        deposit_entry.place(x=700,y=205,width=250,height=30)
        #To get the doposited amount
        deposit=deposit_entry.get()

        def confirm_deposit():
            global Rem,Detail,deposit
            try:
                amount=int(deposit_entry.get())
                deposit=str(amount)
                if amount>0:
                    Rem+=amount
                    balance_label.config(text=f"Balance: ₹{Rem}")
                    self.update()
                    deposit_entry.delete(0, tk.END)
                    Detail='Successful'
                else:
                    tk.messagebox.showerror("Error", "Please enter valid amount.")
                    Detail='Unsuccessful'
                now = datetime.datetime.now(datetime.UTC)
                cursor.execute('insert into Transactions(Username,Password,CVV,Withdraw,Deposit,Balance,TransactionDetail,Date_Time)values("{}","{}","{}","{}","{}","{}","{}","{}")'.format(lst[0],lst[1],lst[2],"0",deposit,Rem,Detail,now.strftime('%Y-%m-%d %H:%M:%S')))
            except ValueError:
                tk.messagebox.showerror("Error", "Please enter a valid amount.")
        confirm_button = tk.Button(self, text="Confirm", command=lambda: confirm_deposit())
        confirm_button.place(x=600,y=280)
        cancel_button=tk.Button(self,text="Cancel",command=lambda: controller.show_frame(SeventhPage))
        cancel_button.place(x=700,y=280)

class SixthPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        passd = tk.Label(self, text='Enter Password:', font=('Arial', 15))
        passd.place(x=400, y=40)
        passd_entry = tk.Entry(self, width=50, bd=5, show='*')
        passd_entry.place(x=600, y=40)

        tree = ttk.Treeview(self)
        tree['show'] = 'headings'
        s = ttk.Style(self)
        s.theme_use('clam')
        s.configure('.', font=('Arial', 11))
        s.configure('Treeview.Heading', foreground='red', font=('Arial', 11, 'bold'))
        tree['columns'] = ("Username", "Password", "CVV", "Withdraw", "Deposit", "Balance", "TransactionDetail", "Date_Time")
        tree.column("Username", width=120, minwidth=120, anchor=tk.CENTER)
        tree.column("Password", width=120, minwidth=120, anchor=tk.CENTER)
        tree.column("CVV", width=80, minwidth=80, anchor=tk.CENTER)
        tree.column("Withdraw", width=100, minwidth=100, anchor=tk.CENTER)
        tree.column("Deposit", width=100, minwidth=100, anchor=tk.CENTER)
        tree.column("Balance", width=100, minwidth=100, anchor=tk.CENTER)
        tree.column("TransactionDetail", width=160, minwidth=160, anchor=tk.CENTER)
        tree.column("Date_Time", width=180, minwidth=180, anchor=tk.CENTER)
        tree.heading("Username", text="USERNAME")
        tree.heading("Password", text="PASSWORD")
        tree.heading("CVV", text="CVV")
        tree.heading("Withdraw", text="WITHDRAW")
        tree.heading("Deposit", text="DEPOSIT")
        tree.heading("Balance", text="BALANCE")
        tree.heading("TransactionDetail", text="TRANSACTION DETAIL")
        tree.heading("Date_Time", text="DATE TIME")
        tree.place(x=80, y=180, width=1200, height=300)

        status_label = tk.Label(self, text='', font=('Arial', 13), fg='red')
        status_label.place(x=600, y=150)

        def detail():
            passd_entry1 = passd_entry.get().strip()
            matched = False
            try:
                with open(r"C:\Users\Hp\Desktop\Python\credential.txt", "r") as f:
                    info = f.readlines()
                    for line in info:
                        parts = line.strip().split(",")
                        if len(parts) >= 2 and parts[1] == passd_entry1:
                            matched = True
                            break
            except:
                status_label.config(text='Error reading credentials file.')
                return

            if not matched:
                status_label.config(text='Incorrect password. Please try again.')
                return

            for row in tree.get_children():
                tree.delete(row)

            try:
                cursor.fetchall()
            except:
                pass

            cursor.execute('SELECT * FROM Transactions WHERE Username = %s', (lst[0],))
            rows = cursor.fetchall()

            if not rows:
                status_label.config(text='No transactions found.')
            else:
                status_label.config(text='')
                for counter, ro in enumerate(rows):
                    tree.insert('', counter, text='', values=ro)

        enter = tk.Button(self, text="OK", font=('Arial', 10), command=detail)
        enter.place(x=600, y=70)
        back = tk.Button(self, text="BACK", font=('Arial', 10), command=lambda: controller.show_frame(SecondPage))
        back.place(x=690, y=70)

class SeventhPage(tk.Frame):
    def __init__(self,parent,controller):
        tk.Frame.__init__(self,parent)
        label=tk.Label(self,text="Your transaction is complete!!",font=('Arial',20))
        label.place(x=400,y=200)
        button=tk.Button(self,text="OK",font=('Arial',10),command=lambda: controller.show_frame(SecondPage))
        button.place(x=400,y=250)

class EightPage(tk.Frame):
    def __init__(self,parent,controller):
        tk.Frame.__init__(self,parent)
        label=tk.Label(self,text="You opted to exit the application",font=('Arial',15))
        label.place(x=400,y=200)
        button=tk.Button(self,text="Confirm",font=('Arial',15),command=self.quit)
        button.place(x=450,y=250)
        button1=tk.Button(self,text="Back",font=("Arial",15),command=lambda: controller.show_frame(SecondPage))
        button1.place(x=700,y=250)

class NinthPage(tk.Frame):
    def __init__(self,parent,controller):
        tk.Frame.__init__(self,parent)
        label=tk.Label(self,text="""
    1.Locate a nearby ATM using map software. If possible, find an ATM that matches the bank that issued your debit card (like using a Chase debit card at a Chase ATM).
     Though you can use your debit card at any ATM, you may be charged additional fees for withdrawing money from an ATM that’s not affiliated with your bank.
     I.Some ATM services, like depositing cash, may only be available at ATMs that match your bank.
     II.You may also be charged additional fees by your bank and the ATM itself
    III.Call your bank in advance to report travel plans and ask if there are extra fees for international ATM withdrawals.
    2.Check your surroundings to ensure you’re safe.
     Make sure the area is well-lit; in most cases, you won’t have to worry about your safety,
     but be on your guard and stand in front of the ATM so that your screen and key presses are not visible to anyone around you.
     I.If possible, choose ATMs in well-trafficked areas and use them only during the day.
    3.Insert your card into the ATM with the card’s chip facing forward.
     In most cases, your card will be a debit card.[3] Debit cards are most frequently used in ATMs and are linked directly to your bank account—so the money you withdraw will come from that account.
     Some credit cards can also be used at ATMs,but the money comes from the card’s line of credit,
     so the ATM transaction will appear on your credit card bill.
     I.If you accidentally insert the card incorrectly, simply remove it, flip it in a different direction, and try again.
     II.The ATM may also have a diagram or animation showing the correct way to insert the card.
    4.Select your language.
     Most ATMs will offer transactions in multiple languages, depending on where the ATM is located. Some ATMs will allow you to select your language before inserting your card, while others will ask
     you afterward.
    5.Enter your PIN when prompted
      "PIN" stands for "personal identification number," and it's typically a four- to six-digit password people use to access their bank account. Enter your PIN when asked to by the machine, making
      sure to shield the pad with your hand so that nearby onlookers can't see it.
      I.The exact length of your PIN may vary depending on the financial institution associated with your ATM card.
      II.For security, never share your PIN with anyone.""",font=('Arial',15))
        label.place(x=5,y=20)
        button=tk.Button(self,text='OK',command=lambda: controller.show_frame(SecondPage))
        button.pack()

class TenthPage(tk.Frame):
    def __init__(self,parent,controller):
        tk.Frame.__init__(self,parent)
##        self.grid_columnconfigure(0, weight=1)
##        self.grid_rowconfigure(0, weight=1)
##        scrollbar = ttk.Scrollbar(self, orient='vertical', command=text.yview)
##        scrollbar.grid(row=0, column=1, sticky=tk.NS)
##        text['yscrollcommand'] = scrollbar.set
        label=tk.Label(self,text='''
1.Login or Register Page
   (i)Login Button
      If you already have an account in this app, you can directly enter the username,password and cvv and press the login button to use the app.

   (ii)Register Button
      If you don't have an account in this app, click on the register button and then enter your username,password,cvv and confirm your password
      to create an account in this app.
      
2.Menu Page
   (i)Withdraw Button
      This button will enable you to withdraw the cash from your account and would update your transaction details and save it for your future
      references.
   (ii)Deposit Button
      This button will enable you to deposit the certain amount of money to your accountand would update your transaction details and save it
      for your future references.
   (iii)Mini statement Button
      This button will enable you to get your all the transaction details till the date you have entered to get a look on your transactions.
   (iv)Exit Button
      This button will let you exit the app when you want

3.Withdraw Button
  This button when clicked opens the page that has the amount entered bar where you can enter the desired amount that is to be drawn from your
  own account.

4.Deposit Button
  This button when clicked opens the page that has the amount you want to deposit in your account.

5.Back Button
  This button will redirect you to the page that has withdraw,deposit,mini statement button on the page.

6.Exit Button
  This will move you to a page where there would be a final decision that you want to exit the app or not.''',font=('Arial',15))
        label.place(x=20,y=30)
class Application(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
 
        # creating a window
        window = tk.Frame(self)
        window.pack()
 
        window.grid_rowconfigure(0, minsize=5000)
        window.grid_columnconfigure(0, minsize=2000)
 
        self.frames = {}
        for F in (FirstPage, SecondPage, ThirdPage, FourthPage, FifthPage, SixthPage,SeventhPage,EightPage,NinthPage,TenthPage):
            frame = F(window, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
 
        self.show_frame(FirstPage)
 
    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()
        self.title("Application")
 
 
app = Application()
app.maxsize(1366, 768)
app.mainloop()

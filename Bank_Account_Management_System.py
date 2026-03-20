import tkinter as tk
from tkinter import messagebox


class BankAccount:
    def __init__(self,name,balance=0):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        messagebox.showinfo("Success",f"{amount} deposited successfully!")
    def withdraw(self,amount):
        if amount>self.balance:
            messagebox.showerror("Error","Insufficient balance!")
        else:
            self.balance-=amount
            messagebox.showinfo("Success!",f"{amount} withdrawn successfully!")
    def check_balance(self):
        messagebox.showinfo("Balance",f"Current Balance: {self.balance}")
account= BankAccount("Sonali")

root=tk.Tk()
root.title("Bank management System")
root.geometry("500x500")

amount_label=tk.Label(root,text="Enter Amount:")
amount_label.pack()

amount_entry=tk.Entry(root)
amount_entry.pack()

deposit_btn=tk.Button(root,text="Deposit",command=lambda:account.deposit(float(amount_entry.get())))
deposit_btn.pack(pady=10)

withdraw_btn=tk.Button(root,text="Withdraw",command=lambda:account.withdraw(float(amount_entry.get())))
withdraw_btn.pack(pady=10)

balance_btn=tk.Button(root,text="Check Balance",command=account.check_balance)
balance_btn.pack(pady=10)

root.mainloop()

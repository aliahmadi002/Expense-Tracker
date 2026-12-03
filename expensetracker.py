import tkinter as tk
import json
import os

class ExpenseTracker():
    def __init__(self, window):
        self.window = window
        self.window.geometry('500x600')
        self.window.title('expense tracker')
        self.expenses = []

        self.top_frame = tk.Frame(window)
        self.top_frame.pack(pady=10, padx=10, anchor='w')

        self.mid_frame = tk.Frame(window)
        self.mid_frame.pack(pady=10, padx=10, fill='both', expand=True)

        self.bottom_frame = tk.Frame(window)
        self.bottom_frame.pack(pady=10, side='bottom')


        self.price = tk.Entry(self.top_frame, width=10, font=('arial', 12),)
        self.price.grid(row=1, column=1, pady=5)
        tk.Label(self.top_frame, text='price').grid(row=1, column=0, sticky='e')

        self.explain = tk.Entry(self.top_frame, width=10, font=('arial', 12))
        self.explain.grid(row=2, column=1, pady=5)
        tk.Label(self.top_frame, text='explanation').grid(row=2, column=0, sticky='e')

        self.category = tk.Entry(self.top_frame, width=10, font=('arial', 12))
        self.category.grid(row=0, column=1, pady=5)
        tk.Label(self.top_frame, text='name').grid(row=0, column=0, sticky='e')

        self.add_expense = tk.Button(self.top_frame, text='add expense', width=15, command= self.add_expenses, fg='green')
        self.add_expense.grid(row=3, column=1, pady=10, sticky='e')

        self.delete_expense = tk.Button(self.top_frame, text='delete expense', width=15, command= self.delete_expenses, fg='red')
        self.delete_expense.grid(row=4, column=1, pady=10, sticky='e')

        self.your_list = tk.Listbox(self.mid_frame, height= 20, width=40, font=('arial', 12))
        self.your_list.pack(fill='both', expand=True)

        self.overall = tk.Label(self.bottom_frame, text='your overall...', font=('arial', 10, 'bold'), fg='green')
        self.overall.pack()
        self.load_data()
    
    def add_expenses(self):
        name = self.category.get()
        price = self.price.get()
        explanation = self.explain.get()
        if not name or not price or not explanation:
            print('please fill all fields')
            return
        try:
            float(price)
        except ValueError:
            print('value error')
            return
        price_float = float(price)
        expense = {'category': name, 'price': price_float, 'description': explanation}
        self.expenses.append(expense)
        self.your_list.insert(tk.END, f'{name} - {price_float} - {explanation}')
        total = 0
        for item in self.expenses:
            total += item['price']
        self.overall.config(text=f'Total: {total}$')
        self.price.delete(0, tk.END)
        self.explain.delete(0, tk.END)
        self.category.delete(0, tk.END)
        self.save_data()

    def delete_expenses(self):
        selected = self.your_list.curselection()
        if not selected:
            print( 'selecte an item first')
            return
        index = selected[0]
        self.your_list.delete(index)
        self.expenses.pop(index)

        total = 0
        for item in self.expenses:
            total += item['price']
        self.overall.config(text=f'total: {total}$')
        self.save_data()



    
    def save_data(self):
        with open('expense.json', 'w') as file:
            json.dump(self.expenses, file)

    def load_data(self):
        if os.path.exists('expense.json'):

            with open('expense.json', 'r') as file:
                self.expenses = json.load(file)

                total = 0
                for item in self.expenses:
                    text = f'{item['category']} - {item['price']} - {item['description']}'
                    self.your_list.insert(tk.END, text)
                    total += item['price']
                self.overall.config(text=f'total: {total}$')







if __name__=='__main__':
    window = tk.Tk()
    app = ExpenseTracker(window)
    window.mainloop()














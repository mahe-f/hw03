import tkinter as tk
from tkinter import messagebox

# Create main window
window = tk.Tk()
window.title("Product Calculator")
window.geometry("300x250")

# Function to calculate product
def calculate_product():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        product = num1 * num2
        result_label.config(text=f"Product: {product}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Labels
label1 = tk.Label(window, text="Enter first number:")
label1.pack(pady=5)

entry_num1 = tk.Entry(window)
entry_num1.pack(pady=5)

label2 = tk.Label(window, text="Enter second number:")
label2.pack(pady=5)

entry_num2 = tk.Entry(window)
entry_num2.pack(pady=5)

# Button
calculate_button = tk.Button(window, text="Calculate Product", command=calculate_product)
calculate_button.pack(pady=10)

# Result Label
result_label = tk.Label(window, text="Product: ")
result_label.pack(pady=10)

# Run the application
window.mainloop()

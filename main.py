import tkinter as tk
from tkinter import ttk, messagebox
import requests

class MealApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Meal Finder App")
        self.root.geometry("800x600")

        ttk.Label(root, text="Search Meal:", font=("Arial", 14)).pack(pady=10)

        self.entry = ttk.Entry(root, width=40)
        self.entry.pack()

        ttk.Button(root, text="Search", command=self.search_meal).pack(pady=10)

        self.output = tk.Text(root, wrap="word")
        self.output.pack(fill="both", expand=True, padx=10, pady=10)

    def search_meal(self):
        meal = self.entry.get().strip()
        if not meal:
            messagebox.showwarning("Warning", "Enter a meal name")
            return

        url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={meal}"
        try:
            response = requests.get(url)
            data = response.json()

            self.output.delete("1.0", tk.END)

            if not data["meals"]:
                self.output.insert(tk.END, "No meal found.")
                return

            meal_data = data["meals"][0]

            result = f"""
Meal Name: {meal_data['strMeal']}
Category: {meal_data['strCategory']}
Area: {meal_data['strArea']}

Instructions:
{meal_data['strInstructions'][:1500]}
"""
            self.output.insert(tk.END, result)

        except Exception as e:
            messagebox.showerror("Error", str(e))

root = tk.Tk()
app = MealApp(root)
root.mainloop()

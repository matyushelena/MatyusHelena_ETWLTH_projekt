import tkinter as tk
import math
import mh_modul

class MHApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MH Számoló App")
        self.root.geometry("300x250")

        self.label = tk.Label(root, text="Írj be egy számot:", font=("Arial", 12), fg="blue")
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 12), width=10, justify="center")
        self.entry.pack(pady=5)

        self.button = tk.Button(root, text="Számolj!", font=("Arial", 12, "bold"), bg="lightgreen", command=self.szamit)
        self.button.pack(pady=10)

        self.result_label = tk.Label(root, text="", font=("Arial", 12), fg="darkred")
        self.result_label.pack(pady=10)

    def szamit(self):
        try:
            szam = float(self.entry.get())
            eredmeny = mh_modul.mh_szamolas(szam)
            gyok = math.sqrt(eredmeny)
            hatvany = math.pow(eredmeny, 2)
            faktorialis = math.factorial(int(szam))

            self.result_label.config(
                text=f"Eredmény: {eredmeny}\nGyök: {gyok}\nHatvány: {hatvany}\nFaktoriális: {faktorialis}"
            )
        except ValueError:
            self.result_label.config(text="Kérlek számot írj be!")
        except Exception as e:
            self.result_label.config(text=f"Hiba történt: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MHApp(root)
    root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
import time
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import sys

sys.setrecursionlimit(5000)

class AppAKA:
    def __init__(self, root):
        self.root = root
        self.root.title("Tugas Besar AKA - Simulasi Pertumbuhan Bakteri")
        self.root.geometry("1000x800")

        input_frame = ttk.LabelFrame(self.root, text=" Parameter Input ", padding=10)
        input_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)

        ttk.Label(input_frame, text="Nilai Basis (x):").grid(row=0, column=0, padx=5)
        self.entry_x = ttk.Entry(input_frame, width=10)
        self.entry_x.insert(0, "2")
        self.entry_x.grid(row=0, column=1, padx=5)

        ttk.Label(input_frame, text="Max Jam (n):").grid(row=0, column=2, padx=5)
        self.entry_n = ttk.Entry(input_frame, width=10)
        self.entry_n.insert(0, "10")
        self.entry_n.grid(row=0, column=3, padx=5)

        self.btn_generate = ttk.Button(input_frame, text="Hitung & Generate", command=self.generate_data)
        self.btn_generate.grid(row=0, column=4, padx=10)

        table_frame = ttk.LabelFrame(self.root, text=" Tabel Hasil Perhitungan ", padding=10)
        table_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=False, padx=10, pady=5)

        columns = ("n", "hasil", "t_iter", "t_recur")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=6)
        self.tree.heading("n", text="Jam (n)")
        self.tree.heading("hasil", text="Jumlah Bakteri (x^n)")
        self.tree.heading("t_iter", text="Waktu Iteratif (ns)")
        self.tree.heading("t_recur", text="Waktu Rekursif (ns)")
        
        self.tree.column("n", width=80, anchor=tk.CENTER)
        self.tree.column("hasil", width=250, anchor=tk.CENTER)
        self.tree.column("t_iter", width=150, anchor=tk.CENTER)
        self.tree.column("t_recur", width=150, anchor=tk.CENTER)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.graph_frame = ttk.Frame(self.root)
        self.graph_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True, padx=10, pady=5)

    def itungan_iteratif(self, x, n):
        jumlahbakteri = 1.0 
        for _ in range(n):
            jumlahbakteri *= x
        return jumlahbakteri

    def itungan_rekursif(self, x, n):
        if n == 0:
            return 1.0
        else:
         x * self.itungan_rekursif(x, n - 1) #taruh dalam else
    
    def generate_data(self):
        try:
            x_val = float(self.entry_x.get())
            max_n = int(self.entry_n.get())

            for item in self.tree.get_children():
                self.tree.delete(item)

            n_values = list(range(max_n + 1))
            iter_times = []
            recur_times = []

            for n in n_values:
                start_i = time.perf_counter_ns()
                res_iter = self.itungan_iteratif(x_val, n)
                end_i = time.perf_counter_ns()
                t_i = end_i - start_i
                
                start_r = time.perf_counter_ns()
                res_recur = self.itungan_rekursif(x_val, n)
                end_r = time.perf_counter_ns()
                t_r = end_r - start_r

                self.tree.insert("", tk.END, values=(n, f"{res_iter:,.2f}", t_i, t_r))
                
                iter_times.append(t_i)
                recur_times.append(t_r)

            self.plot_results(n_values, iter_times, recur_times)

        except ValueError:
            messagebox.showerror("Error", "Masukkan angka yang valid!")
        except RecursionError:
            messagebox.showerror("Error", "Batas rekursi tercapai (Stack Overflow)!")

    def plot_results(self, n_vals, t_iter, t_recur):
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        fig, ax = plt.subplots(figsize=(8, 4), dpi=100)
        ax.plot(n_vals, t_iter, label='Iteratif O(n)', marker='o', color='blue', alpha=0.7)
        ax.plot(n_vals, t_recur, label='Rekursif O(n)', marker='s', color='red', alpha=0.7)
        
        ax.set_title("Analisis Kompleksitas Waktu Eksekusi")
        ax.set_xlabel("Input Size (n jam)")
        ax.set_ylabel("Waktu (Nanoseconds)")
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.6)

        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = AppAKA(root)
    root.mainloop()
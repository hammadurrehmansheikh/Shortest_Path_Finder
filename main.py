import tkinter as tk
from tkinter import ttk, messagebox
from campus_map import CAMPUS_MAP, shortest_path, all_locations

class CampusPathFinder:
    def __init__(self, root):
        self.root = root
        self.root.title("Abasyn University - Campus Path Finder")
        self.root.geometry("1000x1000")
        self.root.minsize(560, 440)
        self.root.configure(bg="#f3f6fb")

        title = tk.Label(
            root, text="Campus Shortest Path Finder",
            font=("Segoe UI", 20, "bold"), bg="#f3f6fb", fg="#172554"
        )
        title.pack(pady=(22, 5))
        subtitle = tk.Label(
            root, text="Find a route between campus locations",
            font=("Segoe UI", 10), bg="#f3f6fb", fg="#475569"
        )
        subtitle.pack(pady=(0, 18))

        panel = tk.Frame(root, bg="white", padx=24, pady=22,
                         highlightbackground="#dbe3ef", highlightthickness=1)
        panel.pack(fill="x", padx=30)

        locations = all_locations()
        tk.Label(panel, text="Starting location", bg="white",
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.start_var = tk.StringVar(value=locations[0])
        self.start_box = ttk.Combobox(panel, textvariable=self.start_var,
                                      values=locations, state="readonly")
        self.start_box.pack(fill="x", pady=(6, 16), ipady=5)

        tk.Label(panel, text="Destination", bg="white",
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.end_var = tk.StringVar(value=locations[-1])
        self.end_box = ttk.Combobox(panel, textvariable=self.end_var,
                                    values=locations, state="readonly")
        self.end_box.pack(fill="x", pady=(6, 18), ipady=5)

        tk.Button(panel, text="Find Shortest Path", command=self.find_route,
                  bg="#2563eb", fg="white", activebackground="#1d4ed8",
                  activeforeground="white", relief="flat",
                  font=("Segoe UI", 11, "bold"), padx=14, pady=10,
                  cursor="hand2").pack(fill="x")

        result_panel = tk.Frame(root, bg="white", padx=24, pady=18,
                                highlightbackground="#dbe3ef", highlightthickness=1)
        result_panel.pack(fill="both", expand=True, padx=30, pady=18)

        tk.Label(result_panel, text="Your route", bg="white",
                 font=("Segoe UI", 12, "bold"), fg="#172554").pack(anchor="w")
        self.result = tk.Text(result_panel, height=7, wrap="word",
                              font=("Segoe UI", 11), bg="#f8fafc",
                              fg="#0f172a", relief="flat", padx=12, pady=12)
        self.result.pack(fill="both", expand=True, pady=(10, 0))
        self.result.insert("1.0", "Select a starting location and destination, then click Find Shortest Path.")
        self.result.config(state="disabled")

        footer = tk.Label(
            root,
            text="Demo campus connections — edit campus_map.py to match actual routes.",
            font=("Segoe UI", 8), bg="#f3f6fb", fg="#64748b"
        )
        footer.pack(pady=(0, 12))

    def show_result(self, text):
        self.result.config(state="normal")
        self.result.delete("1.0", tk.END)
        self.result.insert("1.0", text)
        self.result.config(state="disabled")

    def find_route(self):
        start, end = self.start_var.get(), self.end_var.get()
        if start == end:
            self.show_result(f"You are already at {start}. No travel is needed.")
            return
        route = shortest_path(CAMPUS_MAP, start, end)
        if route is None:
            self.show_result("No route found between these locations. Check the campus connections.")
            return
        lines = [f"Start: {start}", "", "Route:"]
        lines.extend(f"{i}. {place}" for i, place in enumerate(route, start=1))
        lines += ["", f"Total connections: {len(route) - 1}"]
        self.show_result("\n".join(lines))

if __name__ == "__main__":
    window = tk.Tk()
    app = CampusPathFinder(window)
    window.mainloop()
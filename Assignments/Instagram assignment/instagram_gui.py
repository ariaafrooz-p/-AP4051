"""Instagram Desktop Assistant: interface only (demo backend)."""
import queue
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class DemoService:
    """Placeholder for Selenium. Replace these methods with real ones."""

    def login(self, username, password):
        time.sleep(1.5)
        return {"Username": username, "Name": "Demo User", "Followers": 0,
                "Following": 0, "Posts": 0, "Bio": "Demo data, not from Instagram"}

    def logout(self):
        time.sleep(0.5)

    def download_stories(self, folder):
        time.sleep(2)
        return f"Demo only: no files were saved to {folder}"

    def send_message(self, recipient, text):
        time.sleep(1.5)
        return f"Demo only: nothing was sent to {recipient}"


class App(tk.Tk):
    def __init__(self, service):
        super().__init__()
        self.service = service
        self.results = queue.Queue()   # worker thread -> GUI thread
        self.title("Instagram Desktop Assistant")
        self.geometry("620x520")
        self.minsize(560, 480)
        ttk.Style(self).theme_use("clam")

        self.status = tk.StringVar(value="Please log in.")
        self.progress = ttk.Progressbar(self, mode="indeterminate")
        self.action_buttons = []
        self.login_frame = self._build_login()
        self.main_frame = self._build_main()
        ttk.Label(self, textvariable=self.status, padding=8,
                  wraplength=540).pack(side="bottom", fill="x")
        self.progress.pack(side="bottom", fill="x", padx=8)
        self.login_frame.pack(expand=True)
        self.after(100, self._check_results)

    # ---------- layout ----------
    def _button(self, parent, text, command):
        button = ttk.Button(parent, text=text, command=command)
        self.action_buttons.append(button)
        return button

    def _build_login(self):
        frame = ttk.Frame(self, padding=20)
        ttk.Label(frame, text="Log in", font=("Segoe UI", 18, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 15))
        ttk.Label(frame, text="Username").grid(row=1, column=0, sticky="w")
        self.username = ttk.Entry(frame, width=30)
        self.username.grid(row=1, column=1, pady=4, padx=8)
        ttk.Label(frame, text="Password").grid(row=2, column=0, sticky="w")
        self.password = ttk.Entry(frame, width=30, show="•")
        self.password.grid(row=2, column=1, pady=4, padx=8)
        self.password.bind("<Return>", lambda e: self.login())
        self._button(frame, "Log in", self.login).grid(
            row=3, column=1, sticky="e", padx=8, pady=10)
        return frame

    def _build_main(self):
        frame = ttk.Frame(self, padding=10)
        self._button(frame, "Log out", self.logout).pack(anchor="e")
        tabs = ttk.Notebook(frame)
        tabs.pack(fill="both", expand=True, pady=8)

        profile = ttk.Frame(tabs, padding=15)
        tabs.add(profile, text="Profile")
        picture = tk.Canvas(profile, width=100, height=100, highlightthickness=0)
        picture.create_oval(2, 2, 98, 98, fill="#d9dee5", outline="")
        picture.create_text(50, 50, text="Picture")
        picture.grid(row=0, column=0, rowspan=6, sticky="n", padx=(0, 20))
        self.fields = {}
        names = ("Username", "Name", "Followers", "Following", "Posts", "Bio")
        for row, name in enumerate(names):
            ttk.Label(profile, text=name, font=("Segoe UI", 10, "bold")).grid(
                row=row, column=1, sticky="nw", pady=4)
            self.fields[name] = ttk.Label(profile, wraplength=280)
            self.fields[name].grid(row=row, column=2, sticky="w", padx=12)

        stories = ttk.Frame(tabs, padding=15)
        tabs.add(stories, text="Stories")
        self.folder = tk.StringVar()
        ttk.Label(stories, text="Save to folder").pack(anchor="w")
        ttk.Entry(stories, textvariable=self.folder,
                  state="readonly").pack(fill="x", pady=4)
        ttk.Button(stories, text="Choose folder",
                   command=self.choose_folder).pack(anchor="w")
        self._button(stories, "Download stories", self.download).pack(
            anchor="w", pady=15)

        message = ttk.Frame(tabs, padding=15)
        tabs.add(message, text="Direct message")
        ttk.Label(message, text="Recipient username").pack(anchor="w")
        self.recipient = ttk.Entry(message)
        self.recipient.pack(fill="x", pady=4)
        ttk.Label(message, text="Message").pack(anchor="w")
        self.message = tk.Text(message, height=8, wrap="word")
        self.message.pack(fill="both", expand=True, pady=4)
        self._button(message, "Send message", self.send).pack(anchor="e")
        return frame

    # ---------- threading ----------
    def _run(self, status, task, on_success):
        """Run one slow task at a time without freezing the window."""
        self.status.set(status)
        self.progress.start()
        for button in self.action_buttons:
            button.state(["disabled"])

        def worker():
            try:
                self.results.put((on_success, task(), None))
            except Exception as error:
                self.results.put((on_success, None, error))

        threading.Thread(target=worker, daemon=True).start()

    def _check_results(self):
        # Only the GUI thread touches widgets.
        try:
            on_success, value, error = self.results.get_nowait()
        except queue.Empty:
            pass
        else:
            self.progress.stop()
            for button in self.action_buttons:
                button.state(["!disabled"])
            if error:
                self.status.set("The operation failed.")
                messagebox.showerror("Error", str(error))
            else:
                on_success(value)
        self.after(100, self._check_results)

    # ---------- actions ----------
    def login(self):
        if str(self.action_buttons[0]["state"]) == "disabled":
            return
        username, password = self.username.get().strip(), self.password.get()
        if not username or not password:
            messagebox.showwarning("Log in", "Enter a username and password.")
            return
        self.password.delete(0, "end")
        self._run("Logging in…",
                  lambda: self.service.login(username, password), self._show_main)

    def _show_main(self, info):
        for name, label in self.fields.items():
            label.config(text=info[name])
        self.login_frame.pack_forget()
        self.main_frame.pack(fill="both", expand=True)
        self.status.set("Logged in (demo).")

    def logout(self):
        self._run("Logging out…", self.service.logout, self._show_login)

    def _show_login(self, _):
        self.main_frame.pack_forget()
        self.login_frame.pack(expand=True)
        self.recipient.delete(0, "end")
        self.message.delete("1.0", "end")
        self.status.set("Logged out.")

    def choose_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder.set(folder)

    def download(self):
        folder = self.folder.get()
        if not folder:
            messagebox.showwarning("Stories", "Choose a folder first.")
            return
        self._run("Downloading stories…",
                  lambda: self.service.download_stories(folder), self.status.set)

    def send(self):
        recipient = self.recipient.get().strip()
        text = self.message.get("1.0", "end").strip()
        if not recipient or not text:
            messagebox.showwarning("Message", "Enter a recipient and a message.")
        elif messagebox.askyesno("Confirm", f"Send this message to {recipient}?"):
            self._run("Sending…",
                      lambda: self.service.send_message(recipient, text),
                      self.status.set)


if __name__ == "__main__":
    App(DemoService()).mainloop()

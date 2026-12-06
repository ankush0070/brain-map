import customtkinter as ctk


class BrainNotes:
    def __init__(self):
        self.root = ctk.CTk()

        self.root.title("Brain Notes")
        self.root.geometry("1100x700")
        self.root.minsize(800, 500)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = BrainNotes()
    app.run()


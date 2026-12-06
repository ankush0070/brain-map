import customtkinter as ctk


class BrainNotes:
    def __init__(self):
        self.root = ctk.CTk()

        self.root.title("Brain Map")
        self.root.geometry("1100x700")
        self.root.minsize(800, 500)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.create_layout()

    def create_layout(self):
        # Main container
        self.container = ctk.CTkFrame(
            self.root,
            corner_radius=0
        )
        self.container.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self.container,
            width=260,
            corner_radius=0
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # App title
        self.app_title = ctk.CTkLabel(
            self.sidebar,
            text="Brain Notes",
            font=("Arial", 24, "bold")
        )
        self.app_title.pack(padx=20, pady=(25, 20), anchor="w")

        # New note button
        self.new_note_button = ctk.CTkButton(
            self.sidebar,
            text="+ New Note",
            height=38
        )
        self.new_note_button.pack(
            padx=15,
            pady=10,
            fill="x"
        )

        # Search field
        self.search_entry = ctk.CTkEntry(
            self.sidebar,
            placeholder_text="Search notes..."
        )
        self.search_entry.pack(
            padx=15,
            pady=10,
            fill="x"
        )

        # Notes list placeholder
        self.notes_label = ctk.CTkLabel(
            self.sidebar,
            text="Your Notes",
            font=("Arial", 14, "bold")
        )
        self.notes_label.pack(
            padx=20,
            pady=(20, 10),
            anchor="w"
        )

        # Editor area
        self.editor = ctk.CTkFrame(
            self.container,
            corner_radius=0
        )
        self.editor.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Note title
        self.note_title = ctk.CTkEntry(
            self.editor,
            placeholder_text="Note title...",
            font=("Arial", 26, "bold"),
            height=55,
            border_width=0
        )
        self.note_title.pack(
            padx=35,
            pady=(35, 15),
            fill="x"
        )

        # Note content
        self.note_content = ctk.CTkTextbox(
            self.editor,
            font=("Arial", 15),
            border_width=0,
            wrap="word"
        )
        self.note_content.pack(
            padx=35,
            pady=10,
            fill="both",
            expand=True
        )

        # Save status
        self.save_status = ctk.CTkLabel(
            self.editor,
            text="Ready",
            text_color="gray"
        )
        self.save_status.pack(
            padx=35,
            pady=15,
            anchor="e"
        )

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = BrainNotes()
    app.run()


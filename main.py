import customtkinter as ctk
import database


class BrainNotes:
    def __init__(self):
        self.root = ctk.CTk()

        self.root.title("Brain Map")
        self.root.geometry("1100x700")
        self.root.minsize(800, 500)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        database.initialize_database()
        self.current_note_id = None
        self.current_note_id = None
        self.save_job = None
        self.is_loading_note = False
        self.create_layout()


    def schedule_autosave(self, event=None):
        if self.is_loading_note or self.current_note_id is None:
            return

        # Cancel previous scheduled save
        if self.save_job is not None:
            self.root.after_cancel(self.save_job)

        # Save after 800 milliseconds of inactivity
        self.save_job = self.root.after(
            800,
            self.save_current_note
        )


    def save_current_note(self):
        self.save_job = None

        if self.current_note_id is None:
            return

        title = self.note_title.get().strip()
        content = self.note_content.get("1.0", "end-1c")

        if not title:
            title = "Untitled"

        database.update_note(
            self.current_note_id,
            title,
            content
        )

        self.save_status.configure(text="All changes saved")

        self.load_notes()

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
            height=38,
            command=self.create_new_note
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

        self.notes_list = ctk.CTkScrollableFrame(
            self.sidebar,
            fg_color="transparent"
        )
        self.notes_list.pack(
            padx=10,
            pady=5,
            fill="both",
            expand=True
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
        # Editor header
        self.editor_header = ctk.CTkFrame(
          self.editor,
          fg_color="transparent"
)
        self.editor_header.pack(
          padx=35,
          pady=(35, 15),
          fill="x"
)

# Note title
        self.note_title = ctk.CTkEntry(
          self.editor_header,
          placeholder_text="Note title...",
          font=("Arial", 26, "bold"),
          height=55,
          border_width=0
)
        self.note_title.pack(
          side="left",
          fill="x",
          expand=True,
          padx=(0, 15)
)

        # Delete button
        self.delete_button = ctk.CTkButton(
            self.editor_header,
            text="Delete",
            width=90,
            height=38,
            fg_color="#B42318",
            hover_color="#8F1D14",
            command=self.delete_current_note
        )
        self.delete_button.pack(side="right")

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
        self.load_notes()

        self.note_title.bind(
            "<KeyRelease>",
            self.schedule_autosave
        )

        self.note_content.bind(
            "<KeyRelease>",
            self.schedule_autosave
        )

    def select_note(self, note):
        note_id, title, content, created_at, updated_at = note

        self.current_note_id = note_id
        self.is_loading_note = True

        self.note_title.delete(0, "end")
        self.note_title.insert(0, title)

        self.note_content.delete("1.0", "end")
        self.note_content.insert("1.0", content)

        self.is_loading_note = False

        self.save_status.configure(text="Note loaded")

    def load_notes(self):
        # Remove existing note buttons
        for widget in self.notes_list.winfo_children():
            widget.destroy()

        # Retrieve notes from SQLite
        notes = database.get_all_notes()

        for note in notes:
            note_id, title, content, created_at, updated_at = note

            button = ctk.CTkButton(
                self.notes_list,
                text=title,
                anchor="w",
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray80", "gray25"),
                command=lambda n=note: self.select_note(n)
            )
            button.pack(fill="x", pady=3)


    def create_new_note(self):
        note_id = database.create_note()

        self.load_notes()

        notes = database.get_all_notes()

        for note in notes:
            if note[0] == note_id:
                self.select_note(note)
                break


    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = BrainNotes()
    app.run()

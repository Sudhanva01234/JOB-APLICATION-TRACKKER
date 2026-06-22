import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry

from application_model import JobApplication


class AddApplicationScreen:

    def __init__(self, callback):

        self.callback = callback


        self.window = tk.Toplevel()

        self.window.title(
            "Add Application"
        )

        self.window.geometry(
            "400x350"
        )


        tk.Label(
            self.window,
            text="Add Application",
            font=("Arial", 18, "bold")
        ).pack(
            pady=10
        )



        tk.Label(
            self.window,
            text="Company"
        ).pack()


        self.company_entry = tk.Entry(
            self.window,
            width=30
        )

        self.company_entry.pack(
            pady=5
        )



        tk.Label(
            self.window,
            text="Role"
        ).pack()


        self.role_entry = tk.Entry(
            self.window,
            width=30
        )

        self.role_entry.pack(
            pady=5
        )



        tk.Label(
            self.window,
            text="Status"
        ).pack()


        self.status_box = ttk.Combobox(
            self.window,
            values=[
                "Applied",
                "Interview",
                "Offer",
                "Rejected"
            ],
            state="readonly"
        )


        self.status_box.current(0)


        self.status_box.pack(
            pady=5
        )



        tk.Label(
            self.window,
            text="Date"
        ).pack()


        self.date_picker = DateEntry(
            self.window,
            width=20
        )


        self.date_picker.pack(
            pady=5
        )



        tk.Button(
            self.window,
            text="Save",
            command=self.save_application
        ).pack(
            pady=20
        )



    def save_application(self):


        company = self.company_entry.get()

        role = self.role_entry.get()



        if company == "" or role == "":

            messagebox.showerror(
                "Error",
                "Enter all fields"
            )

            return



        application = JobApplication(

            company=company,

            role=role,

            status=self.status_box.get(),

            date=self.date_picker.get()

        )


        self.callback(
            application
        )


        self.window.destroy()
import tkinter as tk
from tkinter import ttk

from add_application import AddApplicationScreen
from application_details import ApplicationDetailsPage


class HomePage:

    def __init__(self, root):

        self.root = root

        self.applications = []


        self.root.title(
            "Job Application Tracker"
        )

        self.root.geometry(
            "700x450"
        )



        title = tk.Label(
            self.root,
            text="Job Applications",
            font=("Arial", 22, "bold")
        )


        title.pack(
            pady=10
        )



        columns = (

            "Company",

            "Role",

            "Status",

            "Date"

        )



        self.table = ttk.Treeview(

            self.root,

            columns=columns,

            show="headings"

        )



        for column in columns:

            self.table.heading(

                column,

                text=column

            )



        self.table.pack(

            fill="both",

            expand=True,

            padx=20,

            pady=20

        )



        self.table.bind(

            "<Double-1>",

            self.open_details

        )



        tk.Button(

            self.root,

            text="+ Add Application",

            command=self.open_add_page,

            width=20

        ).pack(

            pady=10

        )




    def add_application(self, application):


        self.applications.append(

            application

        )


        self.refresh_table()




    def refresh_table(self):


        for row in self.table.get_children():

            self.table.delete(

                row

            )



        for index, app in enumerate(self.applications):

            self.table.insert(

                "",

                tk.END,

                iid=index,

                values=(

                    app.company,

                    app.role,

                    app.status,

                    app.date

                )

            )




    def open_add_page(self):


        AddApplicationScreen(

            self.add_application

        )




    def open_details(self, event):


        selected = self.table.focus()


        if selected:


            ApplicationDetailsPage(

                self.applications[int(selected)]

            )
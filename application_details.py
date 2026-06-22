import tkinter as tk


class ApplicationDetailsPage:

    def __init__(self, application):

        self.window = tk.Toplevel()

        self.window.title(
            "Application Details"
        )

        self.window.geometry(
            "350x250"
        )


        title = tk.Label(
            self.window,
            text="Application Details",
            font=("Arial", 18, "bold")
        )

        title.pack(
            pady=15
        )


        tk.Label(
            self.window,
            text=f"Company: {application.company}",
            font=("Arial", 13)
        ).pack(
            pady=5
        )


        tk.Label(
            self.window,
            text=f"Role: {application.role}",
            font=("Arial", 13)
        ).pack(
            pady=5
        )


        tk.Label(
            self.window,
            text=f"Status: {application.status}",
            font=("Arial", 13)
        ).pack(
            pady=5
        )


        tk.Label(
            self.window,
            text=f"Date: {application.date}",
            font=("Arial", 13)
        ).pack(
            pady=5
        )
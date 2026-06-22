import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from dataclasses import dataclass
from datetime import date


# ---------------- MODEL ----------------

@dataclass
class JobApplication:
    company: str
    role: str
    status: str
    date: str


applications = []


# ---------------- DETAILS PAGE ----------------

def show_details(application):

    window = tk.Toplevel()
    window.title("Application Details")
    window.geometry("350x250")

    tk.Label(
        window,
        text="Application Details",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    tk.Label(
        window,
        text=f"Company: {application.company}",
        font=("Arial", 13)
    ).pack(pady=5)

    tk.Label(
        window,
        text=f"Role: {application.role}",
        font=("Arial", 13)
    ).pack(pady=5)

    tk.Label(
        window,
        text=f"Status: {application.status}",
        font=("Arial", 13)
    ).pack(pady=5)

    tk.Label(
        window,
        text=f"Date: {application.date}",
        font=("Arial", 13)
    ).pack(pady=5)



# ---------------- REFRESH LIST ----------------

def refresh_list():

    for item in tree.get_children():
        tree.delete(item)

    for index, app in enumerate(applications):
        tree.insert(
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



# ---------------- ADD PAGE ----------------

def add_application_page():

    add_window = tk.Toplevel()
    add_window.title("Add Application")
    add_window.geometry("400x350")


    tk.Label(
        add_window,
        text="Add Application",
        font=("Arial", 18, "bold")
    ).pack(pady=10)



    tk.Label(add_window,text="Company").pack()

    company_entry = tk.Entry(
        add_window,
        width=30
    )

    company_entry.pack(pady=5)



    tk.Label(add_window,text="Role").pack()

    role_entry = tk.Entry(
        add_window,
        width=30
    )

    role_entry.pack(pady=5)



    tk.Label(add_window,text="Status").pack()

    status_box = ttk.Combobox(
        add_window,
        values=[
            "Applied",
            "Interview",
            "Offer",
            "Rejected"
        ],
        state="readonly"
    )

    status_box.current(0)
    status_box.pack(pady=5)



    tk.Label(add_window,text="Date").pack()

    date_picker = DateEntry(
        add_window,
        width=20
    )

    date_picker.pack(pady=5)



    def save():

        company = company_entry.get()
        role = role_entry.get()

        if company == "" or role == "":

            messagebox.showerror(
                "Error",
                "Enter all details"
            )

            return


        new_application = JobApplication(

            company=company,
            role=role,
            status=status_box.get(),
            date=date_picker.get()

        )


        applications.append(new_application)

        refresh_list()

        add_window.destroy()



    tk.Button(
        add_window,
        text="Save",
        command=save,
        width=15
    ).pack(pady=20)




# ---------------- MAIN PAGE ----------------

app = tk.Tk()

app.title(
    "Job Application Tracker"
)

app.geometry(
    "700x450"
)



title = tk.Label(

    app,

    text="Job Applications",

    font=("Arial",22,"bold")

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


tree = ttk.Treeview(

    app,

    columns=columns,

    show="headings"

)


for column in columns:

    tree.heading(

        column,

        text=column

    )


tree.pack(

    fill="both",

    expand=True,

    padx=20,

    pady=20

)



def open_selected(event):

    selected = tree.focus()

    if selected:

        show_details(

            applications[int(selected)]

        )



tree.bind(

    "<Double-1>",

    open_selected

)



add_button = tk.Button(

    app,

    text="+ Add Application",

    command=add_application_page,

    bg="purple",

    fg="white",

    width=20

)


add_button.pack(

    pady=10

)


app.mainloop()
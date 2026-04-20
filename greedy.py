import tkinter as tk
from tkinter import messagebox

jobs = []

# Greedy Algorithm Function
def schedule_jobs():
    if not jobs:
        messagebox.showwarning("Warning", "No jobs added!")
        return

    # Sort jobs by profit (descending)
    sorted_jobs = sorted(jobs, key=lambda x: x[2], reverse=True)

    max_deadline = max(job[1] for job in jobs)
    slots = [None] * max_deadline
    total_profit = 0
    selected_jobs = []

    for job in sorted_jobs:
        job_id, deadline, profit = job

        for i in range(min(deadline, max_deadline) - 1, -1, -1):
            if slots[i] is None:
                slots[i] = job_id
                total_profit += profit
                selected_jobs.append(job_id)
                break

    result_text.set(f"Selected Jobs: {selected_jobs}\nTotal Profit: {total_profit}")

# Add Job
def add_job():
    try:
        job_id = entry_id.get()
        deadline = int(entry_deadline.get())
        profit = int(entry_profit.get())

        jobs.append((job_id, deadline, profit))
        listbox.insert(tk.END, f"{job_id} | Deadline: {deadline} | Profit: {profit}")

        entry_id.delete(0, tk.END)
        entry_deadline.delete(0, tk.END)
        entry_profit.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Invalid input!")

# GUI Setup
root = tk.Tk()
root.title("Smart Job Scheduler")
root.geometry("400x450")

tk.Label(root, text="Job ID").pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Label(root, text="Deadline").pack()
entry_deadline = tk.Entry(root)
entry_deadline.pack()

tk.Label(root, text="Profit").pack()
entry_profit = tk.Entry(root)
entry_profit.pack()

tk.Button(root, text="Add Job", command=add_job).pack(pady=5)
tk.Button(root, text="Optimize Schedule", command=schedule_jobs).pack(pady=5)

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, fg="blue").pack()

root.mainloop() iska technologies used btao 

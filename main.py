from collections import deque
from random import Random
import tkinter as tk


class NightShift:
    def __init__(self, root):
        self.root = root
        self.queue = deque()
        self.workers = [None, None]
        self.random = Random(2)
        self.next_job = 1
        self.completed = 0

        root.title("Night Shift")
        root.resizable(False, False)
        root.configure(bg="#151326")

        self.city = tk.Canvas(
            root, width=480, height=246, bg="#151326", highlightthickness=0
        )
        self.city.pack()
        self.city.create_text(
            24, 28, text="NIGHT SHIFT", anchor="w",
            fill="#f3e7dd", font=("Courier", 23, "bold")
        )
        self.city.create_oval(399, 24, 439, 64, fill="#f6cf93", outline="")
        self.city.create_oval(411, 18, 445, 53, fill="#151326", outline="")
        for x, y in [(230, 82), (279, 54), (337, 75), (451, 87), (44, 99)]:
            self.city.create_rectangle(x, y, x + 3, y + 3, fill="#bbb2d3", outline="")

        self.windows = []
        self.labels = []
        for left, roof, title in [(24, 118, "WORKER 1"), (170, 94, "WORKER 2"),
                                 (316, 134, "QUEUE")]:
            self.city.create_rectangle(left, roof, left + 140, 245,
                                       fill="#28223c", outline="")
            self.city.create_rectangle(left, roof, left + 140, roof + 4,
                                       fill="#55476e", outline="")
            center = left + 70
            self.windows.append(self.city.create_rectangle(
                center - 23, 151, center + 23, 179, fill="#413750", outline=""
            ))
            self.city.create_text(center, 197, text=title, fill="#f3e7dd",
                                  font=("Courier", 12, "bold"))
            self.labels.append(self.city.create_text(
                center, 219, fill="#cbc0df", font=("Courier", 11)
            ))

        panel = tk.Frame(root, bg="#211b32", padx=24, pady=14)
        panel.pack(fill="x")
        self.status = tk.Label(panel, bg="#211b32", fg="#f3e7dd",
                               font=("Courier", 12))
        self.status.pack(side="left")
        tk.Button(panel, text="+ Add Job", command=self.add_job,
                  font=("Courier", 13, "bold")).pack(side="right")
        root.bind("<space>", self.add_job_from_key)
        
        self.draw()


    def add_job_from_key(self, _event):
        self.add_job()
        return "break"


    def add_job(self):
        self.queue.append((self.next_job, 1))
        self.next_job += 1
        self.dispatch()
   
   
    def dispatch(self):
        for index, worker in enumerate(self.workers):
            if worker is None and self.queue:
                job, attempt = self.queue.popleft()
                self.workers[index] = (job, attempt, "running")
                duration = self.random.randint(1400, 3300)
                self.root.after(duration, self.finish, index)
        
        self.draw()


    def finish(self, index):
        job, attempt, _ = self.workers[index]
        if attempt == 1 and self.random.random() < 0.35:
            self.workers[index] = (job, attempt, "retry")
            self.root.after(850, self.requeue, index)
            self.draw()
            return

        self.completed += 1
        self.workers[index] = None
        self.dispatch()


    def requeue(self, index):
        job, attempt, _ = self.workers[index]
        self.queue.append((job, attempt + 1))
        self.workers[index] = None
        self.dispatch()


    def draw(self):
        for index, worker in enumerate(self.workers):
            color, label = "#413750", "Idle"
            if worker is not None:
                job, attempt, state = worker
                if state == "retry":
                    color, label = "#ef8296", f"Retry #{job}"
                elif attempt > 1:
                    color, label = "#e9abf4", f"Job #{job} (2)"
                else:
                    color, label = "#ffd686", f"Job #{job}"
            self.city.itemconfigure(self.windows[index], fill=color)
            self.city.itemconfigure(self.labels[index], text=label)


        waiting = len(self.queue)
        self.city.itemconfigure(self.windows[2], fill="#a5a0f4" if waiting else "#413750")
        self.city.itemconfigure(self.labels[2], text=f"{waiting} waiting")
        self.status.config(text=f"Completed  {self.completed}")



if __name__ == "__main__":
    root = tk.Tk()
    NightShift(root)
    root.mainloop()

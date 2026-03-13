import tkinter as tk
from tkinter import messagebox

# ----- Global Variables -----
course_count = 0
percentage_entries = []

# ----- Functions -----
def go_to_course_input():
    start_frame.pack_forget()
    course_frame.pack(fill="both", expand=True)

def create_percentage_inputs():
    global course_count, percentage_entries
    try:
        course_count = int(course_number_entry.get())
        if course_count <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive number")
        return

    course_frame.pack_forget()
    percentage_entries = []

    # Clear previous widgets if returning
    for widget in percentage_frame.winfo_children():
        widget.destroy()

    instruction = tk.Label(percentage_frame, text="Enter your percentages:", font=("Arial", 14))
    instruction.pack(pady=10)

    for i in range(course_count):
        frame = tk.Frame(percentage_frame)
        frame.pack(pady=2)
        label = tk.Label(frame, text=f"Course {i+1}: ", font=("Arial", 12))
        label.pack(side="left")
        entry = tk.Entry(frame)
        entry.pack(side="left")
        percentage_entries.append(entry)

    calculate_btn = tk.Button(percentage_frame, text="Calculate", command=calculate_results, font=("Arial", 12), bg="#4CAF50", fg="white")
    calculate_btn.pack(pady=20)

    percentage_frame.pack(fill="both", expand=True)

def calculate_results():
    try:
        percentages = [float(entry.get()) for entry in percentage_entries]
        for p in percentages:
            if p < 0 or p > 100:
                raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter valid percentages between 0 and 100")
        return

    avg = sum(percentages) / len(percentages)
    gpa = round((avg / 25), 2)  # simple GPA scale: 100% = 4.0

    result_label.config(text=f"Average: {avg:.2f}%\nGPA: {gpa}")
    result_frame.pack(fill="both", expand=True)

def restart():
    result_frame.pack_forget()
    percentage_frame.pack_forget()
    course_frame.pack_forget()
    start_frame.pack(fill="both", expand=True)

# ----- Root Window -----
root = tk.Tk()
root.title("Grade Calculator")
root.geometry("400x500")

# ----- Frames -----
start_frame = tk.Frame(root)
course_frame = tk.Frame(root)
percentage_frame = tk.Frame(root)
result_frame = tk.Frame(root)

# ----- Start Frame -----
start_label = tk.Label(start_frame, text="Welcome to Grade Calculator", font=("Arial", 18))
start_label.pack(pady=50)
start_button = tk.Button(start_frame, text="Start", font=("Arial", 14), bg="#2196F3", fg="white", command=go_to_course_input)
start_button.pack(pady=20)
start_frame.pack(fill="both", expand=True)

# ----- Course Frame -----
course_label = tk.Label(course_frame, text="Enter number of courses:", font=("Arial", 14))
course_label.pack(pady=50)
course_number_entry = tk.Entry(course_frame)
course_number_entry.pack()
course_next_button = tk.Button(course_frame, text="Next", font=("Arial", 12), bg="#2196F3", fg="white", command=create_percentage_inputs)
course_next_button.pack(pady=20)

# ----- Result Frame -----
result_label = tk.Label(result_frame, text="", font=("Arial", 16))
result_label.pack(pady=50)
restart_button = tk.Button(result_frame, text="Restart", font=("Arial", 12), bg="#f44336", fg="white", command=restart)
restart_button.pack(pady=20)

# ----- Start the App -----
root.mainloop()
def percentage_to_gpa(grade):
    if grade >= 90:
        return 4.0
    elif grade >= 85:
        return 3.7
    elif grade >= 80:
        return 3.3
    elif grade >= 77:
        return 3.0
    elif grade >= 73:
        return 2.7
    elif grade >= 70:
        return 2.3
    elif grade >= 67:
        return 2.0
    elif grade >= 63:
        return 1.7
    elif grade >= 60:
        return 1.3
    elif grade >= 50:
        return 1.0
    else:
        return 0.0


grades = []
gpas = []

num_courses = int(input("Enter number of courses: "))

for i in range(num_courses):
    grade = float(input(f"Enter percentage for course {i+1}: "))
    grades.append(grade)
    gpas.append(percentage_to_gpa(grade))

average_percentage = sum(grades) / len(grades)
average_gpa = sum(gpas) / len(gpas)

print("\n------ RESULTS ------")
print(f"Average Percentage: {average_percentage:.2f}%")
print(f"Average GPA (4.0 scale): {average_gpa:.2f}")

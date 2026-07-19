import tkinter as tk
import pyperclip
from checker import check_strength
from generator import generate_deterministic_password
from cracktime import estimate_crack_time

# ---------- Theme Colors ----------
BG_COLOR = "#0D0D0D"
FG_COLOR = "#00FF41"
ENTRY_BG = "#1A1A1A"
BUTTON_BG = "#1A1A1A"
FONT_MAIN = ("Consolas", 11)
FONT_TITLE = ("Consolas", 14, "bold")
FONT_SMALL = ("Consolas", 9)


def run_app():
    window = tk.Tk()
    window.title("PasswordShield")
    window.geometry("600x750")
    window.config(bg=BG_COLOR)

    # ---------- Password Checker Section ----------
    label = tk.Label(window, text="Enter Password", bg=BG_COLOR, fg=FG_COLOR, font=FONT_MAIN)
    label.pack(pady=10)

    password_frame = tk.Frame(window, bg=BG_COLOR)
    password_frame.pack(pady=5)

    password_entry = tk.Entry(password_frame, show="*", width=27, bg=ENTRY_BG, fg=FG_COLOR,
                               insertbackground=FG_COLOR, font=FONT_MAIN, relief="flat")
    password_entry.pack(side="left")

    def toggle_password():
        if password_entry.cget("show") == "*":
            password_entry.config(show="")
            eye_button.config(text="🙈")
        else:
            password_entry.config(show="*")
            eye_button.config(text="👁")

    eye_button = tk.Button(password_frame, text="👁", command=toggle_password, width=3,
                            bg=BUTTON_BG, fg=FG_COLOR, relief="flat",
                        activebackground=BUTTON_BG, activeforeground=FG_COLOR)
    eye_button.pack(side="left", padx=5)

    result_label = tk.Label(window, text="", font=FONT_TITLE, bg=BG_COLOR)
    result_label.pack(pady=5)

    feedback_label = tk.Label(window, text="", font=FONT_SMALL, justify="left", bg=BG_COLOR, fg=FG_COLOR)
    feedback_label.pack(pady=5)

    crack_time_label = tk.Label(window, text="", font=("Consolas", 10, "bold"), bg=BG_COLOR, fg="#FF3131")
    crack_time_label.pack(pady=5)

    def check_password():
        password = password_entry.get()
        score, strength, feedback = check_strength(password)

        result_text = f"Score: {score}/100  |  Strength: {strength}"

        if strength == "Weak":
            color = "#FF3131"
        elif strength == "Medium":
            color = "#FFD700"
        else:
            color = "#00FF41"

        result_label.config(text=result_text, fg=color)
        feedback_label.config(text="\n".join(feedback))

        crack_time = estimate_crack_time(password)
        crack_time_label.config(text=f"Estimated Crack Time: {crack_time}")

    check_button = tk.Button(window, text="Check Strength", command=check_password,
                              bg=BUTTON_BG, fg=FG_COLOR, font=FONT_MAIN, relief="flat")
    check_button.pack(pady=10)

    # ---------- Divider ----------
    divider = tk.Label(window, text="────────────────────────", bg=BG_COLOR, fg=FG_COLOR)
    divider.pack(pady=10)

    # ---------- Deterministic Password Section ----------
    det_label = tk.Label(window, text="Get Strong Password from Your Easy Password",
                          font=FONT_TITLE, bg=BG_COLOR, fg=FG_COLOR)
    det_label.pack(pady=5)

    example_output = generate_deterministic_password("mydog123", "instagram")
    hint_label = tk.Label(window, text=f"Example: instagram + mydog123 → {example_output}",
                           font=("Consolas", 9, "italic"), bg=BG_COLOR, fg="#888888")
    hint_label.pack(pady=2)

    site_frame = tk.Frame(window, bg=BG_COLOR)
    site_frame.pack(pady=5)

    tk.Label(site_frame, text="Website Name:", bg=BG_COLOR, fg=FG_COLOR, font=FONT_MAIN).pack(side="left")
    site_entry = tk.Entry(site_frame, width=20, bg=ENTRY_BG, fg=FG_COLOR,
                           insertbackground=FG_COLOR, font=FONT_MAIN, relief="flat")
    site_entry.pack(side="left", padx=5)

    easy_frame = tk.Frame(window, bg=BG_COLOR)
    easy_frame.pack(pady=5)

    tk.Label(easy_frame, text="Your Easy Password:", bg=BG_COLOR, fg=FG_COLOR, font=FONT_MAIN).pack(side="left")
    easy_password_entry = tk.Entry(easy_frame, show="*", width=20, bg=ENTRY_BG, fg=FG_COLOR,
                                    insertbackground=FG_COLOR, font=FONT_MAIN, relief="flat")
    easy_password_entry.pack(side="left", padx=5)

    det_result_label = tk.Label(window, text="", font=FONT_TITLE, bg=BG_COLOR, fg=FG_COLOR)
    det_result_label.pack(pady=10)

    def generate_det_password():
        user_password = easy_password_entry.get()
        site_name = site_entry.get()

        if user_password == "" or site_name == "":
            det_result_label.config(text="Please fill both fields")
            return

        strong_password = generate_deterministic_password(user_password, site_name)
        det_result_label.config(text=strong_password)

    det_button = tk.Button(window, text="Get Strong Password", command=generate_det_password,
                            bg=BUTTON_BG, fg=FG_COLOR, font=FONT_MAIN, relief="flat")
    det_button.pack(pady=5)

    def copy_to_clipboard():
        password_to_copy = det_result_label.cget("text")

        if password_to_copy == "" or password_to_copy == "Please fill both fields":
            return

        pyperclip.copy(password_to_copy)
        copy_status_label.config(text="✔ Copied to clipboard!")

    copy_button = tk.Button(window, text="Copy Password", command=copy_to_clipboard,
                             bg=BUTTON_BG, fg=FG_COLOR, font=FONT_MAIN, relief="flat")
    copy_button.pack(pady=5)

    copy_status_label = tk.Label(window, text="", font=FONT_SMALL, bg=BG_COLOR, fg=FG_COLOR)
    copy_status_label.pack(pady=2)

    # Trust line
    trust_label = tk.Label(window, text="🔒 Your password never leaves your device.",
                            font=("Consolas", 8, "italic"), bg=BG_COLOR, fg="#888888")
    trust_label.pack(pady=15)

    window.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading

class QuizApp:
    def _init_(self, root):
        self.root = root
        self.root.title("Quizzaders")
        self.root.geometry("1000x700")
        self.root.configure(bg='#1a1a2e')
        self.root.resizable(False, False)
        
        # Quiz data structure (to be filled later)
        self.questions = {}
        self.current_topic = None
        self.current_question = 0
        self.score = 0
        self.timer_seconds = 10
        self.timer_running = False
        
        self.setup_styles()
        self.show_title_screen()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Custom styles
        style.configure('Title.TLabel', font=('Segoe UI', 48, 'bold'), 
                       foreground='#00d4ff', background='#1a1a2e')
        style.configure('Subtitle.TLabel', font=('Segoe UI', 20), 
                       foreground='#ffffff', background='#1a1a2e')
        style.configure('Topic.TButton', font=('Segoe UI', 16, 'bold'),
                       background='#16213e', foreground='white')
        style.configure('Option.TButton', font=('Segoe UI', 14, 'bold'),
                       background='#0f3460', foreground='white')
        style.configure('Next.TButton', font=('Segoe UI', 14, 'bold'),
                       background='#e94560', foreground='white')
        style.configure('Quit.TButton', font=('Segoe UI', 12, 'bold'),
                       background='#ff4757', foreground='white')
        
        # Hover effects
        style.map('Topic.TButton', background=[('active', '#533483')])
        style.map('Option.TButton', background=[('active', '#533483')])
        style.map('Next.TButton', background=[('active', '#ff6b6b')])
        style.map('Quit.TButton', background=[('active', '#ff6d6d')])
    
    def show_title_screen(self):
        # Clear previous content
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Title frame
        title_frame = tk.Frame(self.root, bg='#1a1a2e')
        title_frame.pack(expand=True, fill='both')
        
        # Main title
        title_label = ttk.Label(title_frame, text="QUIZZADERS", style='Title.TLabel')
        title_label.pack(pady=100)
        
        # Subtitle
        subtitle_label = ttk.Label(title_frame, text="Test Your Knowledge", style='Subtitle.TLabel')
        subtitle_label.pack(pady=(0, 50))
        
        # Next button
        next_btn = ttk.Button(title_frame, text="START QUIZ", style='Next.TButton',
                             command=self.show_topic_selection)
        next_btn.pack(pady=20, ipadx=50, ipady=15)
    
    def show_topic_selection(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Header
        header_frame = tk.Frame(self.root, bg='#1a1a2e')
        header_frame.pack(pady=50)
        
        title_label = ttk.Label(header_frame, text="Choose Your Topic", 
                               font=('Segoe UI', 32, 'bold'), foreground='#00d4ff')
        title_label.pack()
        
        # Topics frame
        topics_frame = tk.Frame(self.root, bg='#1a1a2e')
        topics_frame.pack(expand=True)
        
        # Sample topics (replace with real ones later)
        sample_topics = ["Python Programming", "Data Structures", "Web Development", "Algorithms"]
        
        for i, topic in enumerate(sample_topics):
            btn = ttk.Button(topics_frame, text=topic, style='Topic.TButton',
                           command=lambda t=topic: self.start_topic_quiz(t),
                           width=20)
            btn.pack(pady=20, ipadx=30, ipady=15)
    
    def start_topic_quiz(self, topic):
        self.current_topic = topic
        self.current_question = 0
        self.score = 0
        self.questions = self.get_questions_for_topic(topic)
        self.show_question()
    
    def get_questions_for_topic(self, topic):
        # Placeholder - replace with actual questions later
        return [
            {
                "question": f"Sample question {i+1} for {topic}?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correct": 0
            }
            for i in range(10)
        ]
    
    def show_question(self):
        if self.current_question >= 10:
            self.show_results()
            return
        
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True, padx=50, pady=50)
        
        # Header frame with quit button
        header_frame = tk.Frame(main_frame, bg='#16213e', relief='ridge', bd=2)
        header_frame.pack(fill='x', pady=(0, 20))
        
        # Topic and progress labels
        ttk.Label(header_frame, text=f"Topic: {self.current_topic}", 
                 font=('Segoe UI', 14)).pack(side='left', padx=20, pady=10)
        ttk.Label(header_frame, text=f"Question {self.current_question + 1}/10", 
                 font=('Segoe UI', 14)).pack(side='left', padx=20, pady=10)
        
        # Score display
        self.score_label = ttk.Label(header_frame, text=f"Score: {self.score}", 
                                   font=('Segoe UI', 16, 'bold'), foreground='#00ff88')
        self.score_label.pack(side='right', padx=(0, 10), pady=10)
        
        # Quit button in header
        quit_btn = ttk.Button(header_frame, text="❌ Quit Quiz", style='Quit.TButton',
                            command=self.quit_quiz)
        quit_btn.pack(side='right', padx=20, pady=10)
        
        # Question frame
        question_frame = tk.Frame(main_frame, bg='#1a1a2e')
        question_frame.pack(expand=True)
        
        # Question text
        q_data = self.questions[self.current_question]
        question_label = tk.Label(question_frame, 
                                text=q_data["question"],
                                font=('Segoe UI', 20, 'bold'),
                                bg='#1a1a2e', fg='#ffffff',
                                justify='center', wraplength=800)
        question_label.pack(pady=30)
        
        # Timer
        self.timer_label = tk.Label(question_frame, 
                                  text=f"Time: {self.timer_seconds}s",
                                  font=('Segoe UI', 24, 'bold'),
                                  bg='#1a1a2e', fg='#ff6b6b')
        self.timer_label.pack(pady=(0, 20))
        
        # Options frame
        options_frame = tk.Frame(question_frame, bg='#1a1a2e')
        options_frame.pack(pady=20)
        
        self.option_vars = []
        for i, option in enumerate(q_data["options"]):
            var = tk.StringVar()
            self.option_vars.append(var)
            btn = ttk.Button(options_frame, text=option, style='Option.TButton',
                           width=40, command=lambda idx=i: self.select_answer(idx))
            btn.pack(pady=10, padx=20, fill='x')
        
        # Start timer
        self.start_timer()
    
    def quit_quiz(self):
        """Quit current quiz and return to topic selection"""
        self.timer_running = False
        if hasattr(self, 'timer_thread'):
            self.timer_thread.join(timeout=0.1)
        result = messagebox.askyesno("Quit Quiz", 
                                   f"Quit quiz?\nYour current score: {self.score}/20\n\nChoose:\nYes - Return to topic selection\nNo - Continue quiz")
        if result:
            self.show_topic_selection()
    
    def start_timer(self):
        self.timer_running = True
        self.timer_thread = threading.Thread(target=self.timer_countdown)
        self.timer_thread.daemon = True
        self.timer_thread.start()
    
    def timer_countdown(self):
        while self.timer_seconds > 0 and self.timer_running:
            self.timer_label.config(text=f"Time: {self.timer_seconds}s")
            self.root.update()
            time.sleep(1)
            self.timer_seconds -= 1
        
        if self.timer_seconds <= 0 and self.timer_running:
            self.root.after(0, self.time_up)
    
    def select_answer(self, selected_idx):
        self.timer_running = False
        correct_idx = self.questions[self.current_question]["correct"]
        
        if selected_idx == correct_idx:
            self.score += 2
            messagebox.showinfo("Correct!", "Great job! +2 points")
        else:
            self.score -= 1
            messagebox.showerror("Wrong!", f"Correct answer was: {self.questions[self.current_question]['options'][correct_idx]}\n-1 point")
        
        self.update_score_display()
        self.root.after(1000, self.next_question)
    
    def time_up(self):
        self.timer_running = False
        correct_idx = self.questions[self.current_question]["correct"]
        messagebox.showerror("Time's Up!", f"Correct answer was: {self.questions[self.current_question]['options'][correct_idx]}\n-1 point")
        self.score -= 1
        self.update_score_display()
        self.root.after(1000, self.next_question)
    
    def update_score_display(self):
        self.score_label.config(text=f"Score: {self.score}")
    
    def next_question(self):
        self.current_question += 1
        self.timer_seconds = 10
        self.show_question()
    
    def show_results(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Results frame
        results_frame = tk.Frame(self.root, bg='#1a1a2e')
        results_frame.pack(expand=True, fill='both')
        
        # Title
        title_label = ttk.Label(results_frame, text="QUIZ COMPLETE!", 
                               font=('Segoe UI', 40, 'bold'), foreground='#00ff88')
        title_label.pack(pady=80)
        
        # Score display
        score_text = f"Your Score: {self.score}/20"
        score_label = tk.Label(results_frame, text=score_text,
                              font=('Segoe UI', 36, 'bold'),
                              bg='#1a1a2e', fg='#00ff88')
        score_label.pack(pady=30)
        
        # Percentage
        percentage = (self.score / 20) * 100
        perf_label = tk.Label(results_frame, 
                            text=f"{percentage:.1f}%",
                            font=('Segoe UI', 28),
                            bg='#1a1a2e', fg='#ffffff')
        perf_label.pack(pady=10)
        
        # Buttons frame
        btn_frame = tk.Frame(results_frame, bg='#1a1a2e')
        btn_frame.pack(pady=40)
        
        # Play again button
        ttk.Button(btn_frame, text="PLAY AGAIN", style='Next.TButton',
                  command=self.show_topic_selection,
                  width=20).pack(pady=10, ipadx=40, ipady=15)
        
        # Main menu button
        ttk.Button(btn_frame, text="MAIN MENU", style='Topic.TButton',
                  command=self.show_title_screen,
                  width=20).pack(pady=10, ipadx=40, ipady=15)

if __name__== "_main_":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()

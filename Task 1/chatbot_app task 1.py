

import tkinter as tk
from tkinter import font, scrolledtext
import threading
import time
import datetime

from chatbot_brain import ChatbotEngine


C = {
    "bg":         "#0d1117",
    "panel":      "#161b22",
    "card":       "#1c2128",
    "border":     "#30363d",
    "user_bubble":"#1f6feb",
    "bot_bubble": "#21262d",
    "user_text":  "#ffffff",
    "bot_text":   "#e6edf3",
    "accent":     "#58a6ff",
    "green":      "#3fb950",
    "muted":      "#8b949e",
    "text":       "#e6edf3",
    "input_bg":   "#1c2128",
    "send_bg":    "#238636",
    "send_hv":    "#2ea043",
    "clear_bg":   "#21262d",
    "clear_hv":   "#30363d",
    "time_color": "#6e7681",
    "typing":     "#8b949e",
}

BOT_AVATAR  = "🤖"
USER_AVATAR = "🧑"



class ChatApp:

    def __init__(self, root: tk.Tk):
        self.root   = root
        self.engine = ChatbotEngine()
        self.root.title("RuleBot — CodSoft AI Internship Task 1")
        self.root.configure(bg=C["bg"])
        self.root.resizable(True, True)
        self.root.minsize(520, 660)

        self._typing_dots  = 0
        self._typing_job   = None

        self._build_fonts()
        self._build_ui()
        self._post_bot_message(self.engine.get_greeting())

    # ── Fonts ────────────────────────────────────────────────────

    def _build_fonts(self):
        self.fnt = {
            "title":    font.Font(family="Helvetica", size=13, weight="bold"),
            "subtitle": font.Font(family="Helvetica", size=9),
            "bubble":   font.Font(family="Helvetica", size=11),
            "bold":     font.Font(family="Helvetica", size=11, weight="bold"),
            "time":     font.Font(family="Helvetica", size=8),
            "input":    font.Font(family="Helvetica", size=11),
            "btn":      font.Font(family="Helvetica", size=10, weight="bold"),
            "avatar":   font.Font(family="Helvetica", size=14),
        }

    # ── UI Layout ────────────────────────────────────────────────

    def _build_ui(self):
        self._build_header()
        self._build_chat_area()
        self._build_input_area()

    # ── Header ───────────────────────────────────────────────────

    def _build_header(self):
        hdr = tk.Frame(self.root, bg=C["panel"], pady=10)
        hdr.pack(fill="x")

        # Left: avatar + name
        left = tk.Frame(hdr, bg=C["panel"])
        left.pack(side="left", padx=16)

        tk.Label(left, text=BOT_AVATAR, font=self.fnt["avatar"],
                 bg=C["panel"], fg=C["text"]).pack(side="left")

        info = tk.Frame(left, bg=C["panel"])
        info.pack(side="left", padx=(8, 0))
        tk.Label(info, text="RuleBot", font=self.fnt["title"],
                 bg=C["panel"], fg=C["text"]).pack(anchor="w")
        tk.Label(info, text="● Online  •  Rule-Based AI",
                 font=self.fnt["subtitle"], bg=C["panel"], fg=C["green"]).pack(anchor="w")

        # Right: task badge
        badge = tk.Frame(hdr, bg=C["card"],
                         highlightbackground=C["border"], highlightthickness=1)
        badge.pack(side="right", padx=16)
        tk.Label(badge, text="CodSoft  •  Task 1",
                 font=self.fnt["subtitle"], bg=C["card"], fg=C["muted"],
                 padx=8, pady=4).pack()

        # Divider
        tk.Frame(self.root, bg=C["border"], height=1).pack(fill="x")

    # ── Chat area ────────────────────────────────────────────────

    def _build_chat_area(self):
        wrapper = tk.Frame(self.root, bg=C["bg"])
        wrapper.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(wrapper, bg=C["panel"],
                                 troughcolor=C["bg"], width=8)
        scrollbar.pack(side="right", fill="y")

        self.chat_canvas = tk.Canvas(
            wrapper, bg=C["bg"], bd=0, highlightthickness=0,
            yscrollcommand=scrollbar.set
        )
        self.chat_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.chat_canvas.yview)

        # Inner frame that holds all messages
        self.msg_frame = tk.Frame(self.chat_canvas, bg=C["bg"])
        self.canvas_window = self.chat_canvas.create_window(
            (0, 0), window=self.msg_frame, anchor="nw"
        )

        self.msg_frame.bind("<Configure>", self._on_frame_configure)
        self.chat_canvas.bind("<Configure>", self._on_canvas_configure)

        # Mouse wheel scrolling
        self.chat_canvas.bind_all("<MouseWheel>",
            lambda e: self.chat_canvas.yview_scroll(-1 * (e.delta // 120), "units"))

        # Typing indicator label (hidden until needed)
        self.typing_lbl = tk.Label(
            self.msg_frame, text="", font=self.fnt["subtitle"],
            bg=C["bg"], fg=C["typing"], anchor="w", padx=16, pady=2
        )

    def _on_frame_configure(self, event=None):
        self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.chat_canvas.itemconfig(self.canvas_window, width=event.width)

    # ── Input area ───────────────────────────────────────────────

    def _build_input_area(self):
        tk.Frame(self.root, bg=C["border"], height=1).pack(fill="x")

        bottom = tk.Frame(self.root, bg=C["panel"], pady=10)
        bottom.pack(fill="x", side="bottom")

        # Text input
        input_frame = tk.Frame(
            bottom, bg=C["input_bg"],
            highlightbackground=C["border"], highlightthickness=1
        )
        input_frame.pack(side="left", fill="x", expand=True, padx=(14, 8))

        self.input_var = tk.StringVar()
        self.input_box = tk.Entry(
            input_frame, textvariable=self.input_var,
            font=self.fnt["input"], bg=C["input_bg"], fg=C["text"],
            relief="flat", insertbackground=C["text"],
            bd=8
        )
        self.input_box.pack(fill="x", expand=True)
        self.input_box.bind("<Return>", lambda e: self._send())
        self.input_box.focus()

        # Placeholder
        self.input_box.insert(0, "Type a message…")
        self.input_box.configure(fg=C["muted"])
        self.input_box.bind("<FocusIn>",  self._clear_placeholder)
        self.input_box.bind("<FocusOut>", self._restore_placeholder)

        # Buttons
        btn_frame = tk.Frame(bottom, bg=C["panel"])
        btn_frame.pack(side="right", padx=(0, 14))

        send_btn = tk.Button(
            btn_frame, text="Send ➤",
            font=self.fnt["btn"], bg=C["send_bg"], fg="white",
            activebackground=C["send_hv"], activeforeground="white",
            relief="flat", padx=14, pady=6, cursor="hand2",
            command=self._send
        )
        send_btn.pack(side="left", padx=(0, 6))

        clear_btn = tk.Button(
            btn_frame, text="Clear",
            font=self.fnt["btn"], bg=C["clear_bg"], fg=C["muted"],
            activebackground=C["clear_hv"], activeforeground=C["text"],
            relief="flat", padx=12, pady=6, cursor="hand2",
            command=self._clear_chat
        )
        clear_btn.pack(side="left")

    # ── Placeholder helpers ──────────────────────────────────────

    def _clear_placeholder(self, event=None):
        if self.input_box.get() == "Type a message…":
            self.input_box.delete(0, "end")
            self.input_box.configure(fg=C["text"])

    def _restore_placeholder(self, event=None):
        if not self.input_box.get().strip():
            self.input_box.insert(0, "Type a message…")
            self.input_box.configure(fg=C["muted"])

    # ── Message rendering ────────────────────────────────────────

    def _post_user_message(self, text: str):
        """Render a right-aligned user bubble."""
        ts = datetime.datetime.now().strftime("%I:%M %p")
        outer = tk.Frame(self.msg_frame, bg=C["bg"])
        outer.pack(fill="x", pady=(6, 2), padx=12)

        # Time (right)
        tk.Label(outer, text=ts, font=self.fnt["time"],
                 bg=C["bg"], fg=C["time_color"]).pack(side="right", anchor="e", padx=4)

        # Bubble (right)
        bubble = tk.Label(
            outer, text=f"  {text}  ",
            font=self.fnt["bubble"], bg=C["user_bubble"], fg=C["user_text"],
            wraplength=340, justify="left",
            relief="flat", padx=10, pady=8
        )
        bubble.pack(side="right", anchor="e")

        # Avatar
        tk.Label(outer, text=USER_AVATAR, font=self.fnt["avatar"],
                 bg=C["bg"]).pack(side="right", anchor="e", padx=(0, 4))

        self._scroll_to_bottom()

    def _post_bot_message(self, text: str):
        """Render a left-aligned bot bubble, supporting **bold** markdown."""
        ts = datetime.datetime.now().strftime("%I:%M %p")
        outer = tk.Frame(self.msg_frame, bg=C["bg"])
        outer.pack(fill="x", pady=(6, 2), padx=12)

        # Avatar
        tk.Label(outer, text=BOT_AVATAR, font=self.fnt["avatar"],
                 bg=C["bg"]).pack(side="left", anchor="nw", padx=(0, 6))

        right = tk.Frame(outer, bg=C["bg"])
        right.pack(side="left", anchor="w", fill="x", expand=True)

        # Bubble
        bubble_frame = tk.Frame(
            right, bg=C["bot_bubble"],
            highlightbackground=C["border"], highlightthickness=1
        )
        bubble_frame.pack(anchor="w")

        self._render_rich_text(bubble_frame, text)

        # Time
        tk.Label(right, text=ts, font=self.fnt["time"],
                 bg=C["bg"], fg=C["time_color"]).pack(anchor="w", padx=2, pady=(1, 0))

        self._scroll_to_bottom()

    def _render_rich_text(self, parent: tk.Frame, text: str):
        """
        Render text with **bold** support using a Text widget.
        Simulates rich bubble content.
        """
        widget = tk.Text(
            parent, font=self.fnt["bubble"],
            bg=C["bot_bubble"], fg=C["bot_text"],
            relief="flat", bd=0, cursor="arrow",
            wrap="word", state="normal",
            padx=10, pady=8,
            width=46, height=1   # height auto-expands below
        )
        widget.tag_configure("bold", font=self.fnt["bold"])

        # Parse **bold** markers
        parts = text.split("**")
        for i, part in enumerate(parts):
            if not part:
                continue
            if i % 2 == 1:
                widget.insert("end", part, "bold")
            else:
                widget.insert("end", part)

        # Auto-size height
        line_count = int(widget.index("end-1c").split(".")[0])
        widget.configure(height=line_count, state="disabled")
        widget.pack(fill="x")

    def _show_typing(self):
        """Show animated '...' typing indicator."""
        self.typing_lbl.pack(anchor="w", padx=16, pady=(0, 4))
        self._animate_typing()

    def _animate_typing(self):
        dots = "." * (self._typing_dots % 4)
        self.typing_lbl.configure(text=f"{BOT_AVATAR}  RuleBot is typing{dots}")
        self._typing_dots += 1
        self._typing_job = self.root.after(400, self._animate_typing)
        self._scroll_to_bottom()

    def _hide_typing(self):
        if self._typing_job:
            self.root.after_cancel(self._typing_job)
            self._typing_job = None
        self.typing_lbl.pack_forget()
        self._typing_dots = 0

    def _scroll_to_bottom(self):
        self.root.after(50, lambda: self.chat_canvas.yview_moveto(1.0))

    # ── Send logic ───────────────────────────────────────────────

    def _send(self):
        text = self.input_var.get().strip()
        if not text or text == "Type a message…":
            return

        # Clear input
        self.input_var.set("")
        self.input_box.configure(fg=C["text"])

        # Show user bubble
        self._post_user_message(text)

        # Show typing, then get response after short delay (natural feel)
        self._show_typing()

        def _respond():
            time.sleep(0.6 + len(text) * 0.01)   # simulate thinking
            response = self.engine.get_response(text)
            self.root.after(0, lambda: self._on_response(response))

        threading.Thread(target=_respond, daemon=True).start()

    def _on_response(self, response: str):
        self._hide_typing()
        self._post_bot_message(response)

    # ── Clear chat ───────────────────────────────────────────────

    def _clear_chat(self):
        for widget in self.msg_frame.winfo_children():
            if widget is not self.typing_lbl:
                widget.destroy()
        self.engine.turn_count = 0
        self._post_bot_message("Chat cleared! 🧹 Let's start fresh. How can I help?")


# ─────────────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    app  = ChatApp(root)
    root.mainloop()

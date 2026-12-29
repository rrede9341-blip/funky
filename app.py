import json
import os
import tkinter as tk
from pathlib import Path
from tkinter import ttk, messagebox

BG = "#101014"
PANEL = "#19191f"
PANEL2 = "#22222b"
RED = "#e04452"
TEXT = "#f2f2f5"
MUTED = "#9999a5"

CONFIG_DIR = Path(os.getenv("APPDATA", str(Path.home()))) / "FRANCEW-CLIENT"
CONFIG_FILE = CONFIG_DIR / "config.json"

DEFAULTS = {
    "aim_fov": 90, "aim_smooth": 5, "aim_demo": False,
    "trigger_demo": False, "boxes": True, "tracers": True,
    "skeleton": False, "fov_circle": True, "crosshair": True,
    "accent": "Red", "show_preview": True, "menu_key": "INSERT"
}

class FrancewClient(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("FRANCEW CLIENT")
        self.geometry("980x650")
        self.minsize(860, 570)
        self.configure(bg=BG)
        self.settings = DEFAULTS.copy()
        self.load_config()
        self._style()
        self._build()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL2, foreground=MUTED,
                        padding=(18, 10), font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", RED)],
                  foreground=[("selected", "white")])
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("Title.TLabel", background=BG, foreground=TEXT,
                        font=("Segoe UI", 19, "bold"))
        style.configure("TCheckbutton", background=PANEL, foreground=TEXT,
                        font=("Segoe UI", 10), padding=7)
        style.map("TCheckbutton", background=[("active", PANEL)],
                  foreground=[("active", "white")])
        style.configure("Horizontal.TScale", background=PANEL)
        style.configure("TButton", background=RED, foreground="white",
                        padding=(12, 8), font=("Segoe UI", 9, "bold"))
        style.map("TButton", background=[("active", "#f05a67")])

    def _build(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=24, pady=(20, 12))
        tk.Label(header, text="FRANCEW", bg=BG, fg=TEXT,
                 font=("Segoe UI", 22, "bold")).pack(side="left")
        tk.Label(header, text="CLIENT  /  BLUESTACKS 5", bg=BG, fg=RED,
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=12, pady=(10, 0))
        tk.Label(header, text="STANDALONE UI  •  DEMO MODE", bg=BG, fg=MUTED,
                 font=("Segoe UI", 9)).pack(side="right", pady=(10, 0))

        note = tk.Frame(self, bg="#2b2024", highlightbackground="#67333b", highlightthickness=1)
        note.pack(fill="x", padx=24, pady=(0, 14))
        tk.Label(note, text="NOTICE", bg="#2b2024", fg="#ff7883",
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=12, pady=9)
        tk.Label(note, text="Settings and preview are local only — this app does not connect to or modify the game.",
                 bg="#2b2024", fg="#e8cdd0", font=("Segoe UI", 9)).pack(side="left", pady=9)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=24, pady=(0, 20))
        self.tabs = ttk.Notebook(body)
        self.tabs.pack(side="left", fill="both", expand=True)
        self.preview = tk.Frame(body, bg=PANEL, width=270)
        self.preview.pack(side="right", fill="y", padx=(14, 0))
        self.preview.pack_propagate(False)

        self._aim_tab()
        self._trigger_tab()
        self._visuals_tab()
        self._misc_tab()
        self._config_tab()
        self._preview_panel()

    def _tab(self, name):
        frame = ttk.Frame(self.tabs, padding=22)
        self.tabs.add(frame, text=name)
        return frame

    def _section(self, parent, title, subtitle=None):
        tk.Label(parent, text=title, bg=BG, fg=TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 4))
        if subtitle:
            tk.Label(parent, text=subtitle, bg=BG, fg=MUTED,
                     font=("Segoe UI", 9), wraplength=560, justify="left").pack(anchor="w", pady=(0, 14))

    def _toggle(self, parent, label, key):
        var = tk.BooleanVar(value=bool(self.settings.get(key, False)))
        ttk.Checkbutton(parent, text=label, variable=var,
                        command=lambda: self._set(key, var.get())).pack(anchor="w", pady=3)
        return var

    def _slider(self, parent, label, key, low, high):
        row = tk.Frame(parent, bg=BG)
        row.pack(fill="x", pady=10)
        tk.Label(row, text=label, bg=BG, fg=TEXT, font=("Segoe UI", 10, "bold")).pack(anchor="w")
        value = tk.IntVar(value=int(self.settings.get(key, low)))
        scale = ttk.Scale(row, from_=low, to=high, orient="horizontal",
                          command=lambda v: self._set(key, int(float(v))))
        scale.set(value.get())
        scale.pack(fill="x", pady=(6, 0))
        val_label = tk.Label(row, text=str(value.get()), bg=BG, fg=RED,
                             font=("Segoe UI", 9, "bold"))
        val_label.place(relx=1, y=0, anchor="ne")
        scale.configure(command=lambda v, k=key, l=val_label: (self._set(k, int(float(v))), l.config(text=str(int(float(v))))))
        return scale

    def _aim_tab(self):
        tab = self._tab("AIM")
        self._section(tab, "AIM SETTINGS", "Local UI controls for a fictional demo profile. No aiming automation is implemented.")
        self._toggle(tab, "Enable demo profile indicator", "aim_demo")
        self._slider(tab, "FOV display size", "aim_fov", 10, 180)
        self._slider(tab, "Smoothing preview value", "aim_smooth", 1, 20)
        tk.Label(tab, text="These values are saved as preferences only.", bg=BG, fg=MUTED,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=12)

    def _trigger_tab(self):
        tab = self._tab("TRIGGER")
        self._section(tab, "TRIGGER SETTINGS", "A harmless settings mock-up. It does not detect targets or send clicks.")
        self._toggle(tab, "Show trigger demo status", "trigger_demo")
        self._key_row(tab, "Activation key", "menu_key")
        tk.Label(tab, text="No input automation or game hooks are present.", bg=BG, fg=MUTED,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=18)

    def _key_row(self, parent, label, key):
        row = tk.Frame(parent, bg=BG)
        row.pack(fill="x", pady=10)
        tk.Label(row, text=label, bg=BG, fg=TEXT).pack(side="left")
        value = tk.StringVar(value=self.settings.get(key, "INSERT"))
        entry = tk.Entry(row, textvariable=value, width=14, bg=PANEL2, fg=TEXT,
                         insertbackground=TEXT, relief="flat")
        entry.pack(side="right", ipady=6, padx=8)
        entry.bind("<FocusOut>", lambda _e: self._set(key, value.get().strip() or "INSERT"))

    def _visuals_tab(self):
        tab = self._tab("VISUALS")
        self._section(tab, "VISUAL PREVIEW", "Toggle elements in the synthetic preview panel. These are not overlays on Standoff 2.")
        self._toggle(tab, "Player boxes (preview)", "boxes")
        self._toggle(tab, "Tracer lines (preview)", "tracers")
        self._toggle(tab, "Skeleton lines (preview)", "skeleton")
        self._toggle(tab, "FOV circle (preview)", "fov_circle")
        self._toggle(tab, "Crosshair (preview)", "crosshair")

    def _misc_tab(self):
        tab = self._tab("MISC")
        self._section(tab, "MISCELLANEOUS", "Application appearance and local preferences.")
        self._toggle(tab, "Show preview panel", "show_preview")
        row = tk.Frame(tab, bg=BG)
        row.pack(fill="x", pady=12)
        tk.Label(row, text="Accent theme", bg=BG, fg=TEXT).pack(side="left")
        accent = tk.StringVar(value=self.settings.get("accent", "Red"))
        menu = ttk.Combobox(row, textvariable=accent, values=["Red", "Crimson", "Purple"],
                            state="readonly", width=14)
        menu.pack(side="right")
        menu.bind("<<ComboboxSelected>>", lambda _e: self._set("accent", accent.get()))
        ttk.Button(tab, text="Refresh preview", command=self.draw_preview).pack(anchor="w", pady=12)

    def _config_tab(self):
        tab = self._tab("CONFIG")
        self._section(tab, "CONFIGURATION", "Save your interface preferences on this PC.")
        ttk.Button(tab, text="SAVE CONFIG", command=self.save_config).pack(anchor="w", pady=8)
        ttk.Button(tab, text="LOAD CONFIG", command=self.load_config).pack(anchor="w", pady=8)
        ttk.Button(tab, text="RESET DEFAULTS", command=self.reset_config).pack(anchor="w", pady=8)
        self.config_path = tk.Label(tab, text=str(CONFIG_FILE), bg=BG, fg=MUTED,
                                    font=("Segoe UI", 8), wraplength=550, justify="left")
        self.config_path.pack(anchor="w", pady=18)

    def _preview_panel(self):
        tk.Label(self.preview, text="LIVE PREVIEW", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=16, pady=(16, 2))
        tk.Label(self.preview, text="Synthetic scene • not game capture", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8)).pack(anchor="w", padx=16, pady=(0, 10))
        self.canvas = tk.Canvas(self.preview, width=238, height=360, bg="#111820",
                                highlightthickness=1, highlightbackground="#33333d")
        self.canvas.pack(padx=16, pady=4, fill="both", expand=True)
        tk.Label(self.preview, text="FRANCEW CLIENT  •  v1.0", bg=PANEL, fg=RED,
                 font=("Segoe UI", 8, "bold")).pack(pady=12)
        self.draw_preview()

    def draw_preview(self):
        if not hasattr(self, "canvas"):
            return
        c = self.canvas
        c.delete("all")
        w = max(c.winfo_width(), 238)
        h = max(c.winfo_height(), 360)
        c.create_rectangle(0, 0, w, h, fill="#111820", outline="")
        for x in range(0, w, 30):
            c.create_line(x, 0, x, h, fill="#1b2832")
        for y in range(0, h, 30):
            c.create_line(0, y, w, y, fill="#1b2832")
        c.create_text(12, 12, text="DEMO ARENA", anchor="nw", fill="#91a4b2",
                      font=("Segoe UI", 8, "bold"))
        color = {"Red": "#ed5360", "Crimson": "#b72e49", "Purple": "#a477ff"}.get(self.settings.get("accent"), RED)
        cx, cy = w // 2, h // 2
        if self.settings.get("fov_circle"):
            r = min(75, int(self.settings.get("aim_fov", 90) * .55))
            c.create_oval(cx-r, cy-r, cx+r, cy+r, outline=color, dash=(4, 4), width=1)
        targets = [(cx-48, cy-55), (cx+55, cy+30)]
        for tx, ty in targets:
            if self.settings.get("tracers"):
                c.create_line(cx, h-18, tx, ty+26, fill=color, width=1)
            if self.settings.get("boxes"):
                c.create_rectangle(tx-15, ty-26, tx+15, ty+28, outline=color, width=2)
            c.create_oval(tx-5, ty-22, tx+5, ty-12, outline="#f2d5a0", width=2)
            c.create_line(tx, ty-12, tx, ty+12, fill="#d8e0e6", width=2)
            if self.settings.get("skeleton"):
                c.create_line(tx, ty-5, tx-10, ty+4, tx-12, ty+17, fill="#f2d5a0", width=2)
                c.create_line(tx, ty-5, tx+10, ty+4, tx+12, ty+17, fill="#f2d5a0", width=2)
        if self.settings.get("crosshair"):
            c.create_line(cx-8, cy, cx+8, cy, fill="#ffffff", width=2)
            c.create_line(cx, cy-8, cx, cy+8, fill="#ffffff", width=2)
        c.create_text(12, h-12, text="SIMULATED VIEW", anchor="sw", fill="#91a4b2",
                      font=("Segoe UI", 8, "bold"))

    def _set(self, key, value):
        self.settings[key] = value
        self.draw_preview()

    def save_config(self):
        try:
            CONFIG_DIR.mkdir(parents=True, exist_ok=True)
            CONFIG_FILE.write_text(json.dumps(self.settings, indent=2), encoding="utf-8")
            messagebox.showinfo("FRANCEW CLIENT", "Configuration saved.")
        except OSError as exc:
            messagebox.showerror("Save failed", str(exc))

    def load_config(self):
        try:
            if CONFIG_FILE.exists():
                loaded = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                self.settings.update({k: v for k, v in loaded.items() if k in DEFAULTS})
        except (OSError, json.JSONDecodeError):
            pass

    def reset_config(self):
        self.settings = DEFAULTS.copy()
        messagebox.showinfo("FRANCEW CLIENT", "Defaults restored. Save to keep them.")
        self.destroy()
        FrancewClient().mainloop()

    def on_close(self):
        try:
            CONFIG_DIR.mkdir(parents=True, exist_ok=True)
            CONFIG_FILE.write_text(json.dumps(self.settings, indent=2), encoding="utf-8")
        except OSError:
            pass
        self.destroy()

if __name__ == "__main__":
    FrancewClient().mainloop()

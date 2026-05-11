import customtkinter as ctk
import webbrowser

class JournalUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ARAÚJO CONNECT - INFORMATIVO")
        self.geometry("900x700")
        self.minsize(800, 600)
        self.configure(fg_color="#F5E6FF")
        self.protocol("WM_DELETE_WINDOW", self.withdraw)

        self.main_body = ctk.CTkFrame(self, fg_color="transparent")
        self.main_body.pack(fill="both", expand=True, padx=30, pady=20)

        # Grid de Cartões
        self.card_row = ctk.CTkFrame(self.main_body, fg_color="transparent")
        self.card_row.pack(fill="x", pady=(0, 20))
        self.card_row.grid_columnconfigure(0, weight=1, uniform="group")
        self.card_row.grid_columnconfigure(1, weight=2, uniform="group")
        self.card_row.grid_columnconfigure(2, weight=1, uniform="group")

        self.lbl_status = self.make_card(0, "STATUS GERAL", "#8A2BE2")
        self.lbl_head = self.make_card(1, "ALERTA CRÍTICO", "#CC0000", is_main=True)
        self.lbl_maint = self.make_card(2, "MANUTENÇÕES", "#8A2BE2")

        # Detalhes
        self.det_frame = ctk.CTkFrame(self.main_body, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
        self.det_frame.pack(fill="both", expand=True, pady=10)
        self.txt_det = ctk.CTkTextbox(self.det_frame, font=("Segoe UI", 16), fg_color="transparent", text_color="black", wrap="word")
        self.txt_det.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkButton(self, text="✉ ACESSAR GMAIL CORPORATIVO", fg_color="#CC0000", font=("Segoe UI", 18, "bold"), height=55, command=lambda: webbrowser.open("https://mail.google.com")).pack(fill="x", padx=30, pady=10)
        ctk.CTkLabel(self, text="Criado por Déborah Iara Vitor Barbosa", font=("Segoe UI", 11)).pack(pady=5)
        
        self.bind("<Configure>", self.fix_wrap)

    def make_card(self, col, title, color, is_main=False):
        f = ctk.CTkFrame(self.card_row, fg_color="white", corner_radius=15, border_width=1, border_color="#E0E0E0")
        f.grid(row=0, column=col, padx=10, sticky="nsew")
        ctk.CTkLabel(f, text=title, font=("Segoe UI", 14, "bold"), text_color=color).pack(pady=(15, 5))
        lbl = ctk.CTkLabel(f, text="", font=("Georgia", 22 if is_main else 18, "bold"), text_color="black")
        lbl.pack(pady=10, padx=10, fill="both", expand=True)
        return lbl

    def fix_wrap(self, event=None):
        self.lbl_head.configure(wraplength=self.lbl_head.winfo_width() - 20)

    def update_data(self, d):
        self.lbl_status.configure(text=d['label'].upper(), text_color="#28a745" if d['status']=="Verde" else "#CC0000")
        self.lbl_head.configure(text=d['headline'])
        self.txt_det.delete("1.0", "end")
        self.txt_det.insert("1.0", f"INFORMAÇÕES:\n{d['details']}\n\n🛡️ SEGURANÇA: {d['cyber_tip']}")
        self.lbl_maint.configure(text=d['details'].split('\n')[0][:30])
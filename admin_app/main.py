import customtkinter as ctk
import requests

class AdminPanel(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ARAÚJO CONNECT - GESTÃO TI")
        self.geometry("500x800")
        self.configure(fg_color="#F5E6FF")
        
        self.status_colors = {
            "Verde": {"full": "#28a745", "desat": "#8ed5a2"},
            "Amarelo": {"full": "#FFC107", "desat": "#ffe9a7"},
            "Vermelho": {"full": "#DC3545", "desat": "#ffbdbd"}
        }
        self.selected_status = "Verde"

        self.body = ctk.CTkFrame(self, fg_color="transparent")
        self.body.pack(fill="both", expand=True, padx=40, pady=20)

        ctk.CTkLabel(self.body, text="PAINEL DE CONTROLE INFORMATIVO", font=("Segoe UI", 24, "bold"), text_color="#8A2BE2").pack(pady=10)

        # Status Grid
        self.btn_frame = ctk.CTkFrame(self.body, fg_color="transparent")
        self.btn_frame.pack(fill="x", pady=10)
        self.status_btns = {}
        for idx, s in enumerate(["Verde", "Amarelo", "Vermelho"]):
            self.btn_frame.grid_columnconfigure(idx, weight=1)
            btn = ctk.CTkButton(self.btn_frame, text=s, height=45, corner_radius=10, command=lambda val=s: self.change_status(val))
            btn.grid(row=0, column=idx, padx=5, sticky="nsew")
            self.status_btns[s] = btn
        self.change_status("Verde")

        self.lbl_in = self.add_field("Etiqueta de Status", "Ex: Sistemas Normais")
        self.head_in = self.add_field("Manchete do Alerta", "Ex: Falha Crítica no SNGPC")
        
        ctk.CTkLabel(self.body, text="Detalhes Técnicos", font=("Segoe UI", 14, "bold"), text_color="black").pack(anchor="w")
        self.det_in = ctk.CTkTextbox(self.body, height=150, fg_color="white", text_color="black", border_width=1)
        self.det_in.pack(fill="both", expand=True, pady=10)

        self.tip_in = self.add_field("Dica de Cybersecurity", "Lembrete de segurança")
        self.time_in = self.add_field("Intervalo Popup (min)", "15")

        ctk.CTkButton(self.body, text="PUBLICAR EM TEMPO REAL", fg_color="#8A2BE2", height=55, font=("Segoe UI", 18, "bold"), command=self.send).pack(fill="x", pady=20)
        ctk.CTkLabel(self, text="Criado por Déborah Iara Vitor Barbosa", font=("Segoe UI", 11)).pack(pady=10)

    def add_field(self, label, placeholder):
        ctk.CTkLabel(self.body, text=label, font=("Segoe UI", 14, "bold"), text_color="black").pack(anchor="w")
        e = ctk.CTkEntry(self.body, placeholder_text=placeholder, fg_color="white", text_color="black", height=40)
        e.pack(fill="x", pady=5)
        return e

    def change_status(self, s):
        self.selected_status = s
        for k, v in self.status_btns.items():
            v.configure(fg_color=self.status_colors[k]["full"] if k == s else self.status_colors[k]["desat"])

    def send(self):
        url = "http://localhost:8000/broadcast"
        headers = {"X-Araujo-Auth": "ARJ-PROD-7d8a9b2c-e1f4-4d32-b9a1-f2c3d4e5f6g7"}
        payload = {
            "status": self.selected_status, "label": self.lbl_in.get(),
            "headline": self.head_in.get(), "details": self.det_in.get("1.0", "end-1c"),
            "cyber_tip": self.tip_in.get(), "interval": int(self.time_in.get() or 15)
        }
        try: requests.post(url, json=payload, headers=headers)
        except: print("Erro ao conectar com o Backend.")

if __name__ == "__main__":
    AdminPanel().mainloop()
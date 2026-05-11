import customtkinter as ctk
import threading
import json
import websocket # pip install websocket-client
from ui_journal import JournalUI

class AraujoAgent:
    def __init__(self):
        self.view = JournalUI()
        threading.Thread(target=self.connect_ws, daemon=True).start()
        self.view.mainloop()

    def connect_ws(self):
        def on_message(ws, msg):
            data = json.loads(msg)
            self.view.after(0, lambda: self.popup(data))

        ws = websocket.WebSocketApp("ws://localhost:8000/ws", on_message=on_message)
        ws.run_forever()

    def popup(self, data):
        self.view.update_data(data)
        self.view.deiconify()
        self.view.attributes("-topmost", True)
        self.view.focus_force()

if __name__ == "__main__":
    AraujoAgent()
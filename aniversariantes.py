import tkinter as tk
from tkinter import ttk
from datetime import datetime, timedelta
from plyer import notification

# Lista de aniversariantes
aniversariantes = [
    {"nome": "Ana", "data": "2025-09-05"},
    {"nome": "Bruno", "data": "2025-09-10"},
    {"nome": "Carlos", "data": "2025-09-15"}
]

# F para  dias
def dias_para_aniversario(data_str):
    hoje = datetime.today()
    data = datetime.strptime(data_str, "%Y-%m-%d")
    data = data.replace(year=hoje.year)
    if data < hoje:
        data = data.replace(year=hoje.year + 1)
    return (data - hoje).days

# F para cor próxima
def cor_por_proximidade(dias):
    if dias <= 0:
        return "#ff0000"  # vermelho no dia
    elif dias <= 7:
        intensidade = int(255 - (dias/7)*200)
        return f"#ff{intensidade:02x}{intensidade:02x}"  # vermehlho
    else:
        return "#ffffff"  # branco se longe

# Criar janela
root = tk.Tk()
root.title("Calendário de Aniversariantes")

# Criar Treeview
tree = ttk.Treeview(root, columns=("Nome", "Data", "Dias Restantes"), show="headings")
tree.heading("Nome", text="Nome")
tree.heading("Data", text="Data")
tree.heading("Dias Restantes", text="Dias Restantes")
tree.pack(fill="both", expand=True)

# Preencher tabela e verificar notificações
for aniversariante in aniversariantes:
    dias = dias_para_aniversario(aniversariante["data"])
    cor = cor_por_proximidade(dias)
    
    tree.insert("", "end", values=(aniversariante["nome"], aniversariante["data"], dias), tags=(cor,))
    tree.tag_configure(cor, background=cor)
    
    if dias <= 3:  # Notificação 3 dias antes
        notification.notify(
            title="Aniversário Próximo!",
            message=f"O aniversário de {aniversariante['nome']} está chegando em {dias} dias!",
            timeout=10
        )

root.mainloop()

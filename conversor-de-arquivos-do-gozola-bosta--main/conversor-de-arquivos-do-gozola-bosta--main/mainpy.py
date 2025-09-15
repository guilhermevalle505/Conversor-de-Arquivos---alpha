import os 
import pandas as pd 
import tkinter as tk
from tkinter import font, filedialog


class funcoes():
    def __init__(self, caminho, conversoes):
        def janelacaminho():
                caminho = filedialog.askopenfilename(
                    title="Escolha o arquivo desejado:",
                    initialdir="C:/Users/aluno/Downloads",
                    filetypes=[("Todos os arquivos", "*.*")]
                )
                if caminho:
                    label_caminho.config(text=f"Arquivo selecionado: {caminho}")
                else:
                    label_caminho.config(text="Nenhum arquivo selecionado.")
        def leraquivo():
             fimdoarq = os.path.splitext(self.caminho)[1].lower()
             DataFrame = None
             try:
                  if fimdoarq == ".xlsx" or fimdoarq == "xls":
                    dataframe = pd.read_excel(self.caminho)
                    print(f"Arquivo '{os.path.basename(self.caminho)}' lido como Excel.")

                
window = tk.Tk()
window.title("Conversor de formato de Arquivos")
window.geometry("400x200")
window.configure(bg="#000000")

fontep = font.families()

label1 = tk.Label(window,
                   text="Bem vindo ao conversor de Arquivos!",
                   font=("BM space A9", 10), 
                   fg=("#00FF00"),
                   bg=("#000000"))
label1.pack(pady=20) 

label_caminho = tk.Label(window,
                         text="Nenhum arquivo selecionado",
                         font=("BM space A9", 9),
                         fg=("#00FF00"),
                         bg=("#000000"))
label_caminho.pack(pady=10)

botão1 = tk.Button(window,
                   text="Clique aqui para selecionar o arquivo",
                   font=("BM space A9", 9),
                   fg=("#00FF00"),
                   bg=("#000000"),
                   command=label_caminho)
botão1.pack(pady=10)


window.mainloop()




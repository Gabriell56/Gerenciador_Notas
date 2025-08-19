# usar staticmethod para quando chamar função diretamente da classe

import tkinter as tk
from variaveis import cor_fundo, cor_texto, fonte_texto

# chamadas das funções
from logicas.logica_nota import leitura, buscar_nota_por_id 

class Interface_nota:
    def __init__(self, id):
        # pegar nota específica para abrir
        leitura()
        
        nota = buscar_nota_por_id(id) 
        
        titulo = nota['titulo']
        mensagem = nota['mensagem']
        data = nota['data']
        
        # criando janela
        self.janela = tk.Toplevel()
        self.janela.title(titulo)
        self.janela.geometry("600x400")
        self.janela.configure(bg=cor_fundo)
        
        
        frame_mensagem_data = tk.Frame(self.janela, bg=cor_fundo)
        # anchor é para segurar em algum canto, nesse caso superior esquerdo
        frame_mensagem_data.pack(side=tk.TOP, anchor="nw", padx=10, pady=10)  
        
        self.mensagem_label = tk.Label(
            frame_mensagem_data, 
            text="Mensagem", 
            font=fonte_texto, 
            fg=cor_texto, 
            bg=cor_fundo
        )
        self.mensagem_label.pack(anchor="w")
        
        self.mensagem = tk.Message(
            frame_mensagem_data, 
            text=mensagem, 
            font=fonte_texto, 
            fg=cor_texto, 
            bg=cor_fundo, 
            width=500, 
            justify="left"
        )
        self.mensagem.pack(anchor="w", pady=(0, 20))  # pady=(acima, abaixo)
        
        
        self.data_label = tk.Label(
            frame_mensagem_data, 
            text="Data", 
            font=fonte_texto, 
            fg=cor_texto, 
            bg=cor_fundo
        )
        self.data_label.pack(anchor="w")
        
        self.data = tk.Label(
            frame_mensagem_data, 
            text=data, 
            font=fonte_texto, 
            fg=cor_texto, 
            bg=cor_fundo
        )
        self.data.pack(anchor='w')
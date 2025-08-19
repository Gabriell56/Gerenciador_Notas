import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from logicas.logica_nota import leitura, buscar_nota_por_id
from variaveis import cor_fundo, cor_texto, fonte_texto

from logicas.logica_nota import editar_nota

class Interface_editar_nota:
    def __init__(self, id, on_save=None):
        leitura()
        
        self.on_save = on_save
        
        nota = buscar_nota_por_id(id)
        
        self.id = nota["id"]
        self.data = nota["data"]
        
        self.titulo = tk.StringVar(value=nota["titulo"])
        self.mensagem = tk.StringVar(value=nota["mensagem"])
        
        
        self.janela = tk.Toplevel()
        self.janela.title(f"Editando {self.titulo}")
        self.janela.geometry("600x400")
        self.janela.configure(bg=cor_fundo)
        
        frame_editando_dados = tk.Frame(self.janela, bg=cor_fundo)
        frame_editando_dados.pack()
        
        self.titulo_label = tk.Label(
            frame_editando_dados, 
            text="Título",
            font=fonte_texto,
            fg=cor_texto,
            bg=cor_fundo
        )
        self.titulo_entry = tk.Entry(
            frame_editando_dados,
            textvariable=self.titulo,
            font=fonte_texto,
            fg=cor_texto,
            bg=cor_fundo
        )
        
        self.titulo_label.pack()
        self.titulo_entry.pack()
        
        self.mensagem_label = tk.Label(
            frame_editando_dados, 
            text="Mensagem",
            font=fonte_texto,
            fg=cor_texto,
            bg=cor_fundo
        )
        self.mensagem_entry = tk.Text(
            frame_editando_dados,
            font=fonte_texto,
            fg=cor_texto,
            bg=cor_fundo,
            width=40,
            height=5
        )
        
        self.mensagem_label.pack()
        self.mensagem_entry.pack()
        
        
        self.data_label = tk.Label(
            frame_editando_dados,
            text="Data",
            font=fonte_texto,
            fg=cor_texto,
            bg=cor_fundo
        )
        self.data_str = tk.Label(
            frame_editando_dados, 
            text=self.data, 
            font=fonte_texto, 
            fg=cor_texto, 
            bg=cor_fundo
        )
        
        self.data_label.pack()
        self.data_str.pack()
        
        
        frame_enviar = tk.Frame(self.janela, bg=cor_fundo)
        frame_enviar.pack()
        
        self.botao_editar = tk.Button(
            frame_enviar,
            command=self.salvar_edicao,
            text="Editar",
            font=fonte_texto,
            fg=cor_texto,
            bg=cor_fundo
        )
        
        self.botao_editar.pack()
        
    def salvar_edicao(self):
        self.data = datetime.now().strftime("%d/%m/%Y")
        
        nota_editada = {
            "titulo": self.titulo.get(),
            "mensagem": self.mensagem.get(),
            "data": self.data
        }
        
        sucesso = editar_nota(self.id, nota_editada)
        
        if sucesso:
            messagebox.showinfo("Sucesso", "Nota editada com sucesso!")
            if self.on_save:
                self.on_save()
        else:
            messagebox.showerror("Erro", "Nota não encontrada!")
        
        self.janela.destroy()
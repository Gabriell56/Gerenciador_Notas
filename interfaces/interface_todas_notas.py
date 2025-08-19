import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from variaveis import cor_fundo, cor_texto, fonte_texto, fonte_texto_menor

from interfaces.interface_nota import Interface_nota

from logicas.logica_nota import leitura, excluir_nota
from logicas.logicas import on_enter, on_leave

class Interface_todas_notas():
    def __init__(self):
        self.janela = tk.Toplevel()
        self.janela.title("Todas as Notas")
        self.janela.geometry("800x600")
        self.janela.configure(bg=cor_fundo)    
        
        notas = leitura()
        
        # notas, imagens que levam a nota específica
        imagem_nota = Image.open("assets/nota.png")
        imagem_nota = imagem_nota.resize((80, 80))
        self.imagem = ImageTk.PhotoImage(imagem_nota)
        
        frame_notas = tk.Frame(self.janela, bg=cor_fundo)
        frame_notas.pack()
        
        for nota in notas:
            id = nota["id"]
            
            # sub-frame
            frame_nota = tk.Frame(frame_notas, bg=cor_fundo)
            frame_nota.pack(side=tk.LEFT, padx=10, pady=10)
            
            titulo = nota.get("titulo", f"Nota {id}")
            
            titulo_label = tk.Label(frame_nota, text=titulo, font=fonte_texto, fg=cor_texto, bg=cor_fundo)
            titulo_label.pack(padx=1, pady=1)
            
            # lambda usa para caso queira passar parametro
            botao_nota = tk.Button(
                frame_nota,
                command=lambda id=id: self.abrir_nota(id),
                image=self.imagem,
                fg=cor_texto,
                bg=cor_fundo,
                relief="flat"
            )
                
            botao_nota.pack()  # padrão: side=TOP
            # função para deixar botões com cor quando mouse estiver em cima
            self.botao_animado(botao_nota)
                
            botao_excluir = tk.Button(
                frame_nota,
                text="Excluir",
                command=lambda id=id: self.excluir(id, frame_notas),
                font=fonte_texto_menor,
                fg=cor_texto,
                bg=cor_fundo,
                relief="flat"
            )
                
            botao_excluir.pack(pady=(5, 0))
            self.botao_animado(botao_excluir)
        
    def abrir_nota(self, id):
        Interface_nota(id)    
        
    def atualizar_notas(self, frame):
        # widgets que estão dentro do frame (seus filhos)
        for widget in frame.winfo_children():
            widget.destroy()  # limpa frame
            
        self.repetindo_notas(frame) 
        
    def excluir(self, id, frame):
        if messagebox.askyesno("Confirmar", "Deseja realmente excluir essa nota?"):
            excluir_nota(id)
            messagebox.showinfo("Sucesso", "Nota excluída!")
            self.atualizar_notas(frame)
            
    def botao_animado(self, botao):
        botao.bind("<Enter>", on_enter)
        botao.bind("<Leave>", on_leave)
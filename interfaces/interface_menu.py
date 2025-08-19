import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from logicas.logica_nota import leitura, salvar_nota, excluir_nota

# cuidado com a circularidade (um chama o outro que chama o outro ...)
from interfaces.interface_nota import Interface_nota 
from interfaces.interface_todas_notas import Interface_todas_notas
from interfaces.interface_editar_nota import Interface_editar_nota

from PIL import Image, ImageTk

# para evitar retrabalho
from variaveis import cor_fundo, cor_texto, fonte_titulo, fonte_texto, fonte_texto_menor

from logicas.logicas import on_enter, on_leave
from logicas.logica_nota import quantidade_notas as get_quantidade_notas

# evitar sobrescrever nome de função
# != quantidade_notas = quantidade_notas()

# frame != toplevel
# frame = agrupar coisas, interessante para menu

# não dá para colocar 'self.tk'

# para chamar uma função dá própria classe, usa 'self'

# em vez de fazer um frame para várias coisas, faça um frame para um conjunto pequeno
# ex: em vez de frame para todas as notas, faça para cada uma (imagem e exclusão)

class Interface_menu():
    def __init__(self, root):
        # Configurando
        self.root = root
        self.root.title("Gerenciador de Notas")
        self.root.geometry("1000x800")
        self.root.configure(bg=cor_fundo)
        
        # instanciar logo para evitar ficar chamando toda hora
        self.notas = leitura()  
        
        # Titulo
        self.titulo = tk.Label(
            root, 
            text="Gerenciador de Tarefas",
            font=fonte_titulo,
            fg=cor_texto, 
            bg=cor_fundo
        )
        self.titulo.pack(pady=40)
    
        
        # frame para segurar botões
        self.frame_botoes_notas = tk.Frame(root, bg=cor_fundo)
        self.frame_botoes_notas.pack(padx=10, pady=10)
        
        # função para colocar os botões
        self.repetindo_notas(self.frame_botoes_notas)
            
        # FRAME DA PARTE DE CRIAR NOTA
        self.frame_criar_nota = tk.Frame(root, bg=cor_fundo)
        self.frame_criar_nota.pack(padx=10, pady=10)
        
        # parte de criação de nota
        self.titulo_novo = tk.Label(
            self.frame_criar_nota, 
            text="Titulo", 
            font=fonte_texto,
            fg=cor_texto,
            bg=cor_fundo
        )
        self.titulo_novo.pack()
        
        self.titulo_entry = tk.Entry(
            self.frame_criar_nota,
            font=fonte_texto,
            fg=cor_texto, 
            bg=cor_fundo
        )
        self.titulo_entry.pack()
        
        self.label_mensagem = tk.Label(
            self.frame_criar_nota, 
            text="Mensagem",
            font=fonte_texto,
            fg=cor_texto, 
            bg=cor_fundo
        )
        self.label_mensagem.pack()
        
        self.mensagem_entry = tk.Text(
            self.frame_criar_nota,
            height=5,
            fg=cor_texto,
            bg=cor_fundo
        )
        self.mensagem_entry.pack()
        
        self.botao_salvar = tk.Button(
            self.frame_criar_nota,
            text="Salvar", 
            command=lambda: self.criar_nota(self.frame_botoes_notas),
            fg=cor_texto, 
            bg=cor_fundo
        )
        # usa lambda para não ativar logo o botao
        self.botao_salvar.pack(pady=10)
        self.botao_animado(self.botao_salvar)   
            
            
        # frame para botões "Ver tudo" e "Sair"
        self.frame_botoes_resto = tk.Frame(root, bg=cor_fundo)
        self.frame_botoes_resto.pack(expand=True, anchor="center", padx=10, pady=10)
        
        # função para colocar 2 botões ("Ver tudo" e "Sair")
        self.botoes_ver_sair(self.frame_botoes_resto)
        
        self.atualizar_notas(self.frame_botoes_notas)
        
    # repetindo botões em função da quantidades de notas
    def repetindo_notas(self, frame):
        notas = self.notas
        
        # notas, imagens que levam a nota específica
        imagem_nota = Image.open("assets/nota.png")
        imagem_nota = imagem_nota.resize((80, 80))
        self.imagem = ImageTk.PhotoImage(imagem_nota)
        
        i = 0
        for nota in notas:
            i += 1
            
            if i == 6:  # para aparecer 5 notas no menu
                break
            
            id = nota["id"]
            
            # sub-frame
            frame_nota = tk.Frame(frame, bg=cor_fundo)
            frame_nota.pack(side=tk.LEFT, padx=10, pady=10)
            
            # segundo parametro funciona como default
            titulo = nota.get("titulo", f"Nota {id}")
            
            titulo_label = tk.Label(
                frame_nota,
                text=titulo, 
                font=fonte_texto, 
                fg=cor_texto, 
                bg=cor_fundo
            )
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
                
            sub_frame = tk.Frame(frame_nota, bg=cor_fundo)
            sub_frame.pack(pady=(5, 0))    
            
            botao_editar = tk.Button(
                frame_nota,
                text="Editar",
                command=lambda id=id: self.abrir_editar_nota(id),
                font=fonte_texto_menor,
                fg=cor_texto,
                bg=cor_fundo,
                relief="flat"
            )
                
            botao_editar.pack(side="left", padx=2)
            self.botao_animado(botao_editar)
    
            botao_excluir = tk.Button(
                frame_nota,
                text="Excluir",
                command=lambda id=id: self.excluir(id, frame),
                font=fonte_texto_menor,
                fg=cor_texto,
                bg=cor_fundo,
                relief="flat"
            )
                
            botao_excluir.pack(side="left", padx=2)
            self.botao_animado(botao_excluir)
         
    def botoes_ver_sair(self, frame):
        botoes = ["Ver tudo", "Sair"]
        for botao in botoes:
            if botao == "Sair":
                btn = tk.Button(
                    frame, 
                    command=self.root.destroy,  # fecha janela
                    text=botao, 
                    bg=cor_fundo, 
                    font=fonte_texto, 
                    relief="flat"  # bordas (nesse caso, sem borda)
                )
            else:
                btn = tk.Button(
                    frame, 
                    command=self.ver_todas_notas,
                    text=botao, 
                    bg=cor_fundo, 
                    font=fonte_texto, 
                    relief="flat"
                )
            
            # fill="x" é para preencher (nesse caso horizontalmente)
            btn.pack(side=tk.LEFT, padx=5, pady=5, fill="x")   
            self.botao_animado(btn)
    
    def ver_todas_notas(self):
        Interface_todas_notas()
           
    def abrir_nota(self, id):
        Interface_nota(id)
    
    def abrir_editar_nota(self, id):
        # callback é para avisar que editou a nota e atualizar no menu
        Interface_editar_nota(id, on_save=self.atualizar_notas_callback)
    
    def atualizar_notas_callback(self):
        self.atualizar_notas(self.frame_botoes_notas)
    
    def criar_nota(self, frame):
        titulo = self.titulo_entry.get()
        # "1.0": linha 1, caractere 0
        # "end": aponta para depois do ultimo caractere, inclui quebra de linha
        # "end-1c": um caractere antes do fim, remove quebra de linha
        mensagem = self.mensagem_entry.get("1.0", "end-1c")
        data = datetime.now().strftime("%d/%m/%Y")
        
        nova_nota = {
            "titulo": titulo,
            "mensagem":mensagem,
            "data": data
        }
        
        salvar_nota(nova_nota)  # função de outro arquivo
        messagebox.showinfo("Sucesso", "Nota salva com sucesso")
        self.atualizar_notas(frame)
        
    def atualizar_notas(self, frame):
        self.notas = leitura()  # tem que ler pra atualizar né paizão
        
        # widgets que estão dentro do frame (seus filhos)
        for widget in frame.winfo_children():
            widget.destroy()  # limpa frame
            
        self.repetindo_notas(frame) 
        
    def excluir(self, id, frame):
        if messagebox.askyesno("Confirmar", "Deseja realmente excluir essa nota?"):
            self.notas = excluir_nota(self.notas, id)
            messagebox.showinfo("Sucesso", "Nota excluída!")
            self.atualizar_notas(frame)
            
    def botao_animado(self, botao):
        botao.bind("<Enter>", on_enter)
        botao.bind("<Leave>", on_leave)
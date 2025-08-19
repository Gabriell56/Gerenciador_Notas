# criado para tirar essas lógicas da interface

from variaveis import cor_fundo

# "animação" dos botões
def on_enter(e): # quando mouse estiver em cima
    e.widget["background"] = "pink" 
    
def on_leave(e): # não estiver em cima
    e.widget["background"] = cor_fundo
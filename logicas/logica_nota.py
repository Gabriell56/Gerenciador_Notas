import json
import os
from tkinter import messagebox

CAMINHO = "BD/notas.json"

# ler todas as notas disponíveis
def leitura():
    if not os.path.exists(CAMINHO):
        return []
    
    with open(CAMINHO, "r", encoding="utf-8") as arquivo:
        notas_json = json.load(arquivo)

    return notas_json

def escrever(notas):
    if not os.path.exists(CAMINHO):
        return []
    
    with open(CAMINHO, "w", encoding="utf-8") as arquivo:
        json.dump(notas, arquivo, indent=1, ensure_ascii=False)

# menu
def quantidade_notas():
    quantidade = len(leitura())
    
    return quantidade

def gerar_id(quant_notas):
    if not quant_notas:
        return 1
    
    ids = [nota["id"] for nota in quant_notas]
    
    return max(ids) + 1

# nota
# quando user clicar em uma nota, vai buscar e abrir nota
def buscar_nota_por_id(id):
    notas_json = leitura()
        
    # verifica se tem alguma nota correspodente ao id, se não tiver retorna 'None'    
    nota = next((nota for nota in notas_json if nota["id"] == id), None) 
        
    if nota is None:
        messagebox.showerror("Erro", "Nota não encontrada")
        return  # encerra init
    
    return nota

def salvar_nota(nova_nota):
    notas = leitura()
    
    id = gerar_id(notas)
    # add "id" em cima do dicionário 
    nova_nota = {"id": id, **nova_nota}
    notas.append(nova_nota)
    
    escrever(notas)

def editar_nota(id, nota_editada):
    notas = leitura()
    
    for nota in notas:
        if nota["id"] == id:
            nota["titulo"] = nota_editada.get("titulo", nota["titulo"])
            nota["mensagem"] = nota_editada.get("mensagem", nota["mensagem"])
            nota["data"] = nota_editada.get("data", nota["data"])
        
            escrever(notas)
            return True
        
    return False
    
def excluir_nota(notas, id):    
    notas_filtradas = [nota for nota in notas if nota["id"] != id]
    
    escrever(notas_filtradas)
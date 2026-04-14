import tkinter
from tkinter import messagebox

def calcular_bits_paridade(m):
    """Calcula a quantidade de bits de paridade necessários."""
    p = 0
    while (2**p) < (m + p + 1):
        p += 1
    return p

def codificar_hamming(dados):
    """Codifica a mensagem inserindo bits de paridade nas posições corretas."""
    m = len(dados)
    p = calcular_bits_paridade(m)
    codificado = ['0'] * (m + p)
    j = 0
    posicoes_paridade = []

    for i in range(1, m + p + 1):
        if (i & (i - 1)) == 0: 
            posicoes_paridade.append(i)
        else:
            codificado[i-1] = dados[j]
            j += 1

    for i in range(p):
        posicao = 2**i
        valor = 0
        for j in range(1, m + p + 1):
            if j & posicao:
                valor ^= int(codificado[j-1])
        codificado[posicao-1] = str(valor)

    return "".join(codificado), posicoes_paridade

def decodificar_hamming(dados_codificados):
    """Decodifica a mensagem, detecta e corrige erros de 1 bit."""
    n = len(dados_codificados)
    p = 0
    while (2**p) < (n + 1):
        p += 1

    posicao_erro = 0
    for i in range(p):
        posicao = 2**i
        valor = 0
        for j in range(1, n + 1):
            if j & posicao:
                valor ^= int(dados_codificados[j-1])
        posicao_erro += valor * posicao

    lista_decodificada = list(dados_codificados)
    if posicao_erro > 0 and posicao_erro <= n:
        bit_errado = lista_decodificada[posicao_erro-1]
        lista_decodificada[posicao_erro-1] = '1' if bit_errado == '0' else '0'

    dados_originais = ""
    for i in range(1, n + 1):
        if (i & (i - 1)) != 0:
            dados_originais += lista_decodificada[i-1]

    return dados_originais, posicao_erro

def acao_codificar():
    bits = entrada_bits.get()
    if not all(c in '01' for c in bits) or len(bits) == 0 or len(bits) > 8:
        messagebox.showerror("Erro", "Digite até 8 bits válidos (0 ou 1) para codificar.")
        return
    
    codificado, posicoes = codificar_hamming(bits)
    
    resultado_visual = ""
    for i, bit in enumerate(codificado):
        if (i + 1) in posicoes:
            resultado_visual += f"[{bit}] "
        else:
            resultado_visual += f"{bit} "
    
    lbl_resultado.config(
        text=f"Mensagem Codificada:\n{resultado_visual.strip()}\n\nPosições de Paridade: {posicoes}",
        fg=PURPLE
    )

def acao_decodificar():
    bits = entrada_bits.get()
    if not all(c in '01' for c in bits) or len(bits) == 0:
        messagebox.showerror("Erro", "Digite uma sequência de bits válida (0 ou 1).")
        return
    
    decodificado, erro = decodificar_hamming(bits)
    
    decodificado_espacado = " ".join(decodificado)
    
    mensagem = f"Mensagem Original (Decodificada):\n{decodificado_espacado}"
    
    if erro > 0:
        mensagem += f"\n\n[!] Erro detectado e corrigido na posição: {erro}"
    
    lbl_resultado.config(text=mensagem, fg=YELLOW)


BG_COLOR = "#181b28"
TXT_COLOR = "#f8f8f2"
BUTTON_COLOR = "#151722"
BOX_BG = "#151722"
PINK = "#ff5c8d"
PURPLE = "#bd93f9"
YELLOW = "#ffde4b"

janela = tkinter.Tk()
janela.title("Codificador/Decodificador de Hamming")
janela.configure(bg=BG_COLOR)

largura = 450
altura = 250

largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()

pos_x = (largura_tela // 2) - (largura // 2)
pos_y = (altura_tela // 2) - (altura // 2)

janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

tkinter.Label(
    janela, text="Digite os bits da mensagem (Máximo 8):", 
    font=("Consolas", 11, "bold"), 
    bg=BG_COLOR, fg=TXT_COLOR
).pack(pady=10)

entrada_bits = tkinter.Entry(
    janela, font=("Consolas", 13), justify="center",
    bg=BOX_BG, fg=TXT_COLOR, insertbackground=TXT_COLOR, 
    relief="flat", highlightthickness=1, highlightbackground=PINK, highlightcolor=PINK
)
entrada_bits.pack(pady=5)

frame_botoes = tkinter.Frame(janela, bg=BG_COLOR)
frame_botoes.pack(pady=15)

BUTTON_codificar = tkinter.Button(
    frame_botoes, text="Codificar", command=acao_codificar, width=12,
    font=("Consolas", 10, "bold"),
    bg=BUTTON_COLOR, fg=TXT_COLOR, activebackground="#555555", activeforeground=TXT_COLOR, relief="ridge",
    highlightthickness=1, highlightbackground=PURPLE, highlightcolor=PURPLE
)
BUTTON_codificar.grid(row=0, column=0, padx=10)

BUTTON_decodificar = tkinter.Button(
    frame_botoes, text="Decodificar", command=acao_decodificar, width=12,
    font=("Consolas", 10, "bold"),
    bg=BUTTON_COLOR, fg=TXT_COLOR, activebackground="#555555", activeforeground=TXT_COLOR, relief="ridge",
    highlightthickness=1, highlightbackground=YELLOW, highlightcolor=YELLOW
)
BUTTON_decodificar.grid(row=0, column=1, padx=10)

lbl_resultado = tkinter.Label(janela, text="", font=("Consolas", 11, "bold"), bg=BG_COLOR)
lbl_resultado.pack(pady=10)

janela.mainloop()

from pathlib import Path

import customtkinter as ctk

from interface.estilo.cores import Cores
from interface.estilo.fontes import FONTE

PASTA_PROJETO = Path(__file__).resolve().parents[2]
CAMINHO_LOGO = PASTA_PROJETO / "assets" / "imagens" / "logo.png"

LARGURA_FORM = 312


def carregar_logo(largura):
    """Retorna a logo como CTkImage, ou None se não puder carregar."""
    try:
        from PIL import Image

        imagem = Image.open(CAMINHO_LOGO)
        # Remove a área transparente em volta da logo.
        imagem = imagem.crop(imagem.getbbox())
        altura = round(largura * imagem.height / imagem.width)

        return ctk.CTkImage(
            light_image=imagem, dark_image=imagem, size=(largura, altura)
        )
    except (ImportError, OSError):
        return None


def cabecalho(master, titulo, subtitulo):
    frame = ctk.CTkFrame(master, fg_color="transparent")
    frame.pack(fill="x", pady=(0, 24))

    ctk.CTkLabel(
        frame, text=titulo,
        font=(FONTE, 26, "bold"), text_color=Cores.TEXTO
    ).pack(anchor="w")

    ctk.CTkLabel(
        frame, text=subtitulo,
        font=(FONTE, 13), text_color=Cores.TEXTO_SUAVE
    ).pack(anchor="w")


def corpo_em_colunas(master):
    corpo = ctk.CTkFrame(master, fg_color="transparent")
    corpo.pack(fill="both", expand=True)
    corpo.grid_columnconfigure(1, weight=1)
    corpo.grid_rowconfigure(0, weight=1)
    return corpo


def card(master):
    return ctk.CTkFrame(
        master, fg_color=Cores.SUPERFICIE, corner_radius=12,
        border_width=1, border_color=Cores.BORDA
    )


def titulo_card(master, texto):
    ctk.CTkLabel(
        master, text=texto,
        font=(FONTE, 15, "bold"), text_color=Cores.TEXTO
    ).pack(anchor="w", padx=24, pady=(20, 16))


def rotulo(master, texto):
    ctk.CTkLabel(
        master, text=texto,
        font=(FONTE, 12), text_color=Cores.TEXTO_SUAVE
    ).pack(anchor="w", padx=24)


def campo(master, texto, show=None, placeholder="", mascara=None,
          com_dica=False):
    rotulo(master, texto)

    entrada = ctk.CTkEntry(
        master, width=LARGURA_FORM, height=40, corner_radius=8,
        border_width=1, border_color=Cores.BORDA,
        fg_color=Cores.CAMPO, text_color=Cores.TEXTO,
        placeholder_text=placeholder,
        placeholder_text_color=Cores.PLACEHOLDER,
        font=(FONTE, 13), show=show
    )
    entrada.pack(fill="x", padx=24, pady=(4, 2 if com_dica else 14))

    if com_dica:
        entrada.dica = dica(master)

    if mascara:
        aplicar_mascara(entrada, mascara)

    return entrada


def dica(master, texto=""):
    rotulo_dica = ctk.CTkLabel(
        master, text=texto, height=18,
        font=(FONTE, 11), text_color=Cores.TEXTO_SUAVE
    )
    rotulo_dica.pack(anchor="w", padx=24, pady=(0, 10))
    return rotulo_dica


TECLAS_IGNORADAS = {
    "Left", "Right", "Up", "Down", "Home", "End", "Tab",
    "Shift_L", "Shift_R", "Control_L", "Control_R",
}


def aplicar_mascara(entrada, formatar, ao_mudar=None):
    """Reformata o texto do campo a cada tecla digitada."""

    def atualizar(evento=None):
        if evento is not None and evento.keysym in TECLAS_IGNORADAS:
            return

        texto = entrada.get()
        novo = formatar(texto)

        if novo != texto:
            entrada.delete(0, "end")
            entrada.insert(0, novo)
            entrada.icursor("end")

        if ao_mudar:
            ao_mudar(novo)

    entrada.bind("<KeyRelease>", atualizar, add="+")
    entrada.atualizar_mascara = atualizar


def limpar_campo(entrada):
    entrada.delete(0, "end")
    if hasattr(entrada, "atualizar_mascara"):
        entrada.atualizar_mascara()


def menu(master, texto, valores, comando=None):
    rotulo(master, texto)

    opcoes = ctk.CTkOptionMenu(
        master, values=valores, command=comando,
        width=LARGURA_FORM, height=40,
        corner_radius=8, dynamic_resizing=False,
        fg_color=Cores.CAMPO, text_color=Cores.TEXTO,
        button_color=Cores.BORDA, button_hover_color=Cores.BORDA_FORTE,
        dropdown_fg_color=Cores.SUPERFICIE, dropdown_text_color=Cores.TEXTO,
        dropdown_hover_color=Cores.FUNDO_APP,
        font=(FONTE, 13), dropdown_font=(FONTE, 13)
    )
    opcoes.pack(fill="x", padx=24, pady=(4, 14))
    return opcoes


def botao_primario(master, texto, comando):
    botao = ctk.CTkButton(
        master, text=texto, command=comando,
        width=LARGURA_FORM, height=42, corner_radius=8,
        fg_color=Cores.PRIMARIA, hover_color=Cores.PRIMARIA_HOVER,
        text_color=Cores.TEXTO_SOBRE_PRIMARIA,
        font=(FONTE, 14, "bold")
    )
    botao.pack(fill="x", padx=24, pady=(6, 24))
    return botao


def lista(master):
    caixa = ctk.CTkTextbox(
        master, fg_color=Cores.SUPERFICIE, text_color=Cores.TEXTO,
        font=(FONTE, 13), border_width=0, wrap="word"
    )
    caixa.pack(fill="both", expand=True, padx=16, pady=(0, 16))
    caixa.configure(state="disabled")
    return caixa


def escrever_lista(caixa, texto):
    caixa.configure(state="normal")
    caixa.delete("1.0", "end")
    caixa.insert("end", texto)
    caixa.configure(state="disabled")


"""Identidade visual do sistema.

- cores.py       -> paleta (classe Cores)
- fontes.py      -> família de fonte
- componentes.py -> campos, botões, cards e logo reutilizáveis

Uso nas telas:
    from interface import estilo
    from interface.estilo import Cores

    estilo.campo(...)
    Cores.PRIMARIA
"""

from interface.estilo.cores import Cores
from interface.estilo.fontes import FONTE
from interface.estilo.componentes import (
    CAMINHO_LOGO,
    LARGURA_FORM,
    aplicar_mascara,
    botao_primario,
    cabecalho,
    campo,
    card,
    carregar_logo,
    corpo_em_colunas,
    dica,
    escrever_lista,
    limpar_campo,
    lista,
    menu,
    rotulo,
    titulo_card,
)

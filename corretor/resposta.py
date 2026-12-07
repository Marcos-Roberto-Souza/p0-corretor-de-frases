"""Tratamento da resposta: extrai o texto, limpa e separa os campos."""
import re
from dataclasses import dataclass

from corretor.erros import RespostaInvalida

# Uma correção não deve ser muito maior que a frase original.
# Acima desse limite, o modelo provavelmente devolveu um texto explicativo.
FATOR_MAXIMO = 3
FOLGA = 30


@dataclass(frozen=True)
class Correcao:
    """Resultado de uma correção, já separado em dois campos."""

    frase_corrigida: str
    explicacao: str


def extrair_texto(resposta) -> str:
    """Pega o texto dentro da resposta bruta da LLM."""
    try:
        texto = resposta["message"]["content"]
    except (KeyError, TypeError):
        raise RespostaInvalida(
            "A resposta do modelo veio em um formato inesperado."
        ) from None
    if not isinstance(texto, str):
        raise RespostaInvalida("A resposta do modelo veio em um formato inesperado.")
    return texto


def limpar_texto(texto: str) -> str:
    """Remove o bloco <think>, as marcas <frase> e os asteriscos do Markdown."""
    texto = re.sub(r"<think>.*?</think>", "", texto, flags=re.DOTALL)
    texto = re.sub(r"</?frase>", "", texto)
    return texto.replace("**", "").strip()


def separar_campos(texto: str) -> Correcao:
    """Separa a frase corrigida da explicação.

    O modelo às vezes esquece o rótulo "Frase corrigida:". Por isso o que
    vale é o rótulo "O que mudou:": o texto antes dele é a frase corrigida.
    """
    partes = re.split(r"O que mudou:", texto, maxsplit=1, flags=re.IGNORECASE)
    if len(partes) != 2:
        raise RespostaInvalida(
            "A resposta do modelo veio fora do formato esperado. Tente novamente."
        )
    frase = re.sub(r"^\s*Frase corrigida:", "", partes[0], flags=re.IGNORECASE).strip()
    explicacao = partes[1].strip()
    if not frase or not explicacao:
        raise RespostaInvalida("A resposta do modelo veio incompleta. Tente novamente.")
    return Correcao(frase_corrigida=frase, explicacao=explicacao)


def tratar_resposta(resposta, frase_original: str | None = None) -> Correcao:
    """Faz o caminho completo: extrai, limpa, confere se não é vazia e separa.

    Se a frase original for informada, recusa correções longas demais e
    troca a explicação por "Nada mudou." quando a frase não foi alterada.
    """
    texto = limpar_texto(extrair_texto(resposta))
    if not texto:
        raise RespostaInvalida("O modelo devolveu uma resposta vazia. Tente novamente.")
    correcao = separar_campos(texto)
    if frase_original is not None:
        limite = FATOR_MAXIMO * len(frase_original) + FOLGA
        if len(correcao.frase_corrigida) > limite:
            raise RespostaInvalida(
                "A correção devolvida pelo modelo veio longa demais. Tente novamente."
            )
        if correcao.frase_corrigida == frase_original:
            # Nada foi alterado: o programa sabe disso sem depender do modelo.
            return Correcao(frase_corrigida=frase_original, explicacao="Nada mudou.")
    return correcao
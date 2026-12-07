"""
    Testes do tratamento da resposta da LLM.
"""
import pytest

from corretor.erros import RespostaInvalida
from corretor.resposta import tratar_resposta
from tests.falsos import resposta_com

def test_resposta_normal():
    resposta = resposta_com(
        "Frase corrigida: Hello, how are you?\nO que mudou: Pontuação."
    )
    correcao = tratar_resposta(resposta)
    assert correcao.frase_corrigida == "Hello, how are you?"
    assert correcao.explicacao == "Pontuação."
    
    
def test_resposta_sem_o_rotulo_frase_corrigida():
    resposta = resposta_com("Hello, how are you?\nO que mudou: Pontuação.")
    assert tratar_resposta(resposta).frase_corrigida == "Hello, how are you?"
    

def test_remove_markdown_e_bloco_think():
    resposta = resposta_com(
        "<think>pensando</think>**Frase corrigida:** Hello.\n**O que mudou:** Nada mudou."
    )
    correcao = tratar_resposta(resposta)
    assert correcao.frase_corrigida == "Hello."
    assert correcao.explicacao == "Nada mudou."
    
    
@pytest.mark.parametrize(
    "resposta",
    [
        resposta_com(""),
        resposta_com("  "),
        resposta_com("<think>só pensamento</think>"),
        resposta_com("Hello, how are you?"),
        resposta_com("Frase corrigida: \nO que mudou: Pontuação."),
        {"outra_coisa": 1},
        {"message": {}},
        None,
    ],
)

def test_resposta_vazia_ou_fora_do_formato_e_recusada(resposta):
    with pytest.raises(RespostaInvalida):
        tratar_resposta(resposta)
        
def test_resposta_as_marcas_frase_da_resposta():
    resposta = resposta_com(
        "Frase corrigida: <frase>Que banana!</frase>\nO que mudou: Pontuação."
    )
    assert tratar_resposta(resposta).frase_corrigida == "Que banana!"


def test_correcao_muito_maior_que_a_frase_e_recusada():
    longo = "qeu a banana não é correto, pois banana é um substantivo comum." * 4
    resposta = resposta_com(
        f"Frase corrigida: {longo}\nO que mudou: Acento."
    )
    with pytest.raises(RespostaInvalida):
        tratar_resposta(resposta, "que banana")
        
        
def test_correcao_de_tamanho_normal_e_aceita():
    resposta = resposta_com(
        "Frase corrigida: Que banana!\nO que mudou: Maiúscula e pontuação."
    )
    assert tratar_resposta(resposta, "que banana").frase_corrigida == "Que banana!"
    
    
def test_frase_igual_a_original_vira_nada_mudou():
    resposta = resposta_com(
        "Frase corrigida: I went to the market yesterday.\n"
        "O que mudou: Maiúscula no início da frase."
    )
    correcao = tratar_resposta(resposta, "I went to the market yesterday.")
    assert correcao.frase_corrigida == "I went to the market yesterday."
    assert correcao.explicacao == "Nada mudou."
    
    
def test_frase_diferente_da_original_mantem_a_explicacao_do_modelo():
    resposta = resposta_com("Frase corrigida: Hello, how are you?\nO que mudou: Pontuação.")
    assert tratar_resposta(resposta, "hello how are you").explicacao == "Pontuação."
    
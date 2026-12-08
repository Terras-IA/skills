import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts'))
from checar_chat import checar  # noqa: E402


def fortes(t):
    return [a for a in checar(t) if a[0] == 'forte']


def test_mensagem_dele_passa():
    assert checar('blz. entendido. nao faco nada agora. bom fds!') == []
    assert checar('pode usar tudo\naparece inteira, sem cortar') == []


def test_texto_pronto_e_ponto_final():
    assert fortes('Fico à disposição para qualquer dúvida.')
    assert fortes('ta no ar.')


def test_balao_longo_e_lista():
    assert fortes(' '.join(['palavra'] * 16))
    assert fortes('- item um')


def test_saudacao_pode_ter_maiuscula():
    assert all('maiúscula' not in a[2] for a in checar('Fala Felipe, tudo bem ?'))


def test_trocas():
    assert any('vc' in a[2] for a in checar('você viu?'))

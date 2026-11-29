from decoder import ALFABETO, decodificar


def cifrar(texto, chave):
    b16 = ""
    for c in texto:
        b16 += ALFABETO[ord(c) >> 4] + ALFABETO[ord(c) & 15]
    return "".join(
        ALFABETO[(ALFABETO.index(c) + ALFABETO.index(chave)) % 16] for c in b16
    )


def test_ida_e_volta():
    mensagem = "ola mundo"
    for chave in ALFABETO:
        assert decodificar(cifrar(mensagem, chave), chave) == mensagem

import pytest
from AC1 import extrai_autor_ano_pagina

@pytest.mark.parametrize("ref,expected", [
    ("Mises (1949, p.258)", "Mises (1949, p.258) → Autor: Mises, Ano: 1949, Pág: p.258"),
    ("(Mises, 1996, pp. 538-86)", "(Mises, 1996, pp. 538-86) → Autor: Mises, Ano: 1996, Pág: pp. 538-86"),
    ("(von Mises, 1963, p.254)", "(von Mises, 1963, p.254) → Autor: von Mises, Ano: 1963, Pág: p.254"),
    ("(Mises, 1920, 121-122)", "(Mises, 1920, 121-122) → Autor: Mises, Ano: 1920, Pág: 121-122"),
    ("(Mises 1949, 236-237)", "(Mises 1949, 236-237) → Autor: Mises, Ano: 1949, Pág: 236-237"),
    ("(Mises 1920, 109)", "(Mises 1920, 109) → Autor: Mises, Ano: 1920, Pág: 109"),
    ("(Mises 1920, p.162)", "(Mises 1920, p.162) → Autor: Mises, Ano: 1920, Pág: p.162"),
    ("(von Mises, 1949: 351)", "(von Mises, 1949: 351) → Autor: von Mises, Ano: 1949, Pág: 351"),
    ("(Mises 1966: 493)", "(Mises 1966: 493) → Autor: Mises, Ano: 1966, Pág: 493"),
    ("(Hayek 1976:71)", "(Hayek 1976:71) → Autor: Hayek, Ano: 1976, Pág: 71"),
    ("(von Mises 1998, p. 270)", "(von Mises 1998, p. 270) → Autor: von Mises, Ano: 1998, Pág: p. 270"),
    ("(Mises 1949, p. 3)", "(Mises 1949, p. 3) → Autor: Mises, Ano: 1949, Pág: p. 3"),
    ("(Mises 1985b, p. 236)", "(Mises 1985b, p. 236) → Autor: Mises, Ano: 1985, Pág: p. 236"),
    ("(Mises 1957b, 372)", "(Mises 1957b, 372) → Autor: Mises, Ano: 1957, Pág: 372"),
    ("(Mises, pp. 105-6)", "(Mises, pp. 105-6) → Autor: Mises, Ano: None, Pág: pp. 105-6"),
    ("(Mises, 1949, p. 3)", "(Mises, 1949, p. 3) → Autor: Mises, Ano: 1949, Pág: p. 3"),
    ("(L Von Mises 1949, pp. 393)", "(L Von Mises 1949, pp. 393) → Autor: L Von Mises, Ano: 1949, Pág: pp. 393"),
    ("(L Von Mises 1949 , pp. 393)", "(L Von Mises 1949 , pp. 393) → Autor: L Von Mises, Ano: 1949, Pág: pp. 393"),
    ("(C Berg 2022)", "(C Berg 2022) → Autor: C Berg, Ano: 2022, Pág: None"),
])
def test_extrai_autor_ano_pagina(ref, expected):
    autor, ano, pagina = extrai_autor_ano_pagina(ref)
    result = f"{ref} → Autor: {autor}, Ano: {ano}, Pág: {pagina}"
    assert result == expected

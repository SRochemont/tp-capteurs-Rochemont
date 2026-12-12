from capteurs import moyenne, depasse_seuil


def test_moyenne():
    assert moyenne([10, 20, 30]) == 20


def test_depasse_seuil_vrai():
    assert depasse_seuil(70.5, 65) is True


def test_depasse_seuil_faux():
    # cas où le seuil n'est pas dépassé
    assert depasse_seuil(60, 65) is False

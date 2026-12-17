from dados import oficinas

def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    # 1. Substitua o pass pela sua validação.
    texto = texto.strip()
    if texto == "":
        return None, "Informe o tamanho do grupo."
    try:
        tamanho = int(texto)
    except ValueError:
        return None, "O tamanho deve ser um valor inteiro ."
    if tamanho < 1 or tamanho > 8:
        return None, "A quantidade deve ser de pelo menos 1 uma pessoa e no máximo 8."
    
    return tamanho, None


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    # 2. Substitua o pass pela sua consulta.
    lista_de_oficinas = []
    for oficina in oficinas:
        if oficinas['aberta'] == True and oficinas['vagas'] >= tamanho:
            lista_de_oficinas.append(oficina)
        return lista_de_oficinas
        


# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#
# Robótica e Cinema para um grupo de 4 pessoas:
#
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
#

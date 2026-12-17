def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for f in faixas:
        if f['codigo'] == codigo:
            return f
    else:
        return None
    


def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    total = 0
    for f in faixas:
        if not f['tocada']:
            total += f['minutos']
    else:
        return total


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    codigo = texto
    if not codigo:
        return 'vazio'

    f = localizar(faixas, codigo)
    if f is None:
        return 'inexistente'
    
    if f == ['tocada'] == True:
        return 'repetida'


# Explique sua decisão nos três espaços a seguir.

# 1. Trecho que distingue as duas gravações de “Maré”:
#O codigo de cada faixa a7 e d8 na busca exata, já que o titulo é igual mas a duração muda

# 2. Total após o primeiro envio e motivo:
#7 min, por q o painel começa com 9 min e quando registra ela sai da conta q ainda não tocou

# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#poderia ocorrer de quando pedir d8 o sistema marcar a7 por que têm o mesmo nome

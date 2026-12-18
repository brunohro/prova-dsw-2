from django.core.exceptions import ValidationError

def validar_minimo_palavras(valor):
    max_size = "20 palavras" # está incorreto

    if valor == max_size:
        raise ValidationError(
            'O resumo deve ter no minimo 20 palavras'
        )

def validar_tamanho_arquivo(tamanho):
    max_size = 10 * 1024 * 1024 #10mb 

    if tamanho.size > max_size:
        raise ValidationError(
            'A imagem não pode ultrapassar 10 MB'
        )
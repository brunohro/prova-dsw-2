## Respostas descritivas para a prova

1 - Porque os validadores eles não criam um novo campo, e sim definem regras para o determinado campo. As regras definidas nos models passam a valer automaticamente no admin e no formulário, pois eles herdam configurações das models, caso as configurações fossem escritas no admin.py ficariam duplicadas.

2 - O csrf_token é uma medida de segurança para o formulário, e caso ele não esteja no formulário do tipo post, é retornado um erro 403 não permitindo o envio.

3 - O ProjetoDeleteView só exclui formulário do tipo post, para evitar excluir dados acidentamente. No caso de um get, caso a página fosse recarregada os dados corriam risco de serem perdidos.


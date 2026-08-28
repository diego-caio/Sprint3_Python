# ============================================================
#  JOVI CamAssist - Assistente Inteligente de Fotografia
#  Challenge 2026 - FIAP x JOVI Smartphone
#  Sprint 3 - Computational Thinking with Python
# ============================================================
#
#  Descrição:
#  Sistema que simula um assistente de câmera para estudantes,
#  ajudando a escolher modos, registrar fotos e avaliar qualidade.
#
#  Alterações desta Sprint (em relação à Sprint 2):
#  - As funções foram reorganizadas em subrotinas menores, cada
#    uma responsável por uma única tarefa (princípio da
#    responsabilidade única).
#  - Praticamente todas as funções agora recebem dados via
#    PARÂMETRO e devolvem resultado via RETURN, em vez de
#    apenas manipular as listas globais diretamente.
#  - O import de "datetime" foi movido para o topo do arquivo
#    (boa prática: imports sempre no início do módulo).
#  - As validações de entrada foram mantidas e reforçadas,
#    agora isoladas em funções próprias de validação
#    (ex.: validar_descricao, validar_contexto, validar_nota),
#    o que facilita reaproveitamento e testes.
# ============================================================

import datetime


# ---------- Armazenamento global (listas) ----------
historico_fotos = []  # Lista de fotos registradas pelo usuário (lista de dicionários)
avaliacoes = []  # Lista de avaliações realizadas (lista de dicionários)


# ============================================================
#  FUNÇÕES AUXILIARES GERAIS
# ============================================================

def linha():
    """Imprime uma linha separadora para melhor visualização."""
    print("-" * 55)


def cabecalho(titulo):
    """
    Exibe um cabeçalho formatado para cada funcionalidade.
    Parâmetro:
        titulo (str): texto que aparece no cabeçalho.
    """
    linha()
    print(f"  📷  JOVI CamAssist  |  {titulo}")
    linha()


def obter_horario_atual():
    """
    Retorna a data/hora atual formatada como string.
    Retorno:
        str: horário no formato dd/mm/aaaa hh:mm:ss
    """
    return datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")


# ============================================================
#  FUNCIONALIDADE 1 — Sugestão de Modo de Câmera
# ============================================================

def obter_mapa_modos():
    """
    Monta e retorna o dicionário de cenários -> (modo, dica).
    Regra de negócio: cada cenário tem um modo ideal e uma dica
    específica para estudantes.
    Retorno:
        dict: mapeamento {opção: (modo, dica)}
    """
    return {
        "1": ("Documento / Ultra HD",
              "Ideal para fotografar apostilas, quadros e slides.\n"
              "     Mantenha o celular paralelo ao papel para evitar distorções."),
        "2": ("Retrato",
              "Ótimo para fotos em eventos e confraternizações.\n"
              "     Use boa iluminação frontal para destacar o rosto."),
        "3": ("Noturno",
              "Perfeito para ambientes com pouca luz, como festas e saídas.\n"
              "     Apoie o celular em uma superfície para evitar tremidos."),
        "4": ("Panorâmica",
              "Excelente para fotografar campus, laboratórios e espaços amplos.\n"
              "     Gire o celular devagar e de forma constante."),
        "5": ("Câmera Lenta",
              "Divertido para registrar momentos dinâmicos e esportivos.\n"
              "     Garanta iluminação suficiente para melhor qualidade."),
        "6": ("Foto em Movimento",
              "Ideal para capturar ação em feiras, apresentações e eventos.\n"
              "     Acompanhe o movimento do sujeito com a câmera."),
    }


def exibir_opcoes_cenario():
    """Imprime na tela as opções de cenário disponíveis para o usuário."""
    print("\n  Em qual cenário você está?\n")
    print("  [1] Sala de aula / Estudando")
    print("  [2] Evento / Confraternização")
    print("  [3] Ambiente noturno / Festa")
    print("  [4] Área aberta / Campus")
    print("  [5] Atividade esportiva / Dinâmica")
    print("  [6] Apresentação / Feira de projetos")
    linha()


def validar_opcao(opcao, opcoes_validas):
    """
    Valida se a opção digitada está entre as opções válidas.
    Parâmetros:
        opcao (str): valor digitado pelo usuário.
        opcoes_validas (iterable): coleção de chaves aceitas.
    Retorno:
        bool: True se a opção for válida, False caso contrário.
    """
    return opcao in opcoes_validas


def solicitar_opcao_cenario(mapa_modos):
    """
    Pede repetidamente ao usuário uma opção de cenário até que
    seja válida, reutilizando validar_opcao().
    Parâmetro:
        mapa_modos (dict): dicionário de opções válidas.
    Retorno:
        str: opção validada escolhida pelo usuário.
    """
    while True:
        opcao = input("  Digite o número do cenário: ").strip()
        if validar_opcao(opcao, mapa_modos):
            return opcao
        print("  ⚠️  Opção inválida! Digite um número de 1 a 6.")


def exibir_recomendacao(modo, dica):
    """
    Exibe o modo recomendado e a dica correspondente.
    Parâmetros:
        modo (str): nome do modo de câmera recomendado.
        dica (str): texto de dica de uso.
    """
    print(f"\n  ✅  Modo recomendado: {modo}")
    print(f"\n  💡  Dica: {dica}")
    linha()


def sugerir_modo():
    """
    Orquestra a funcionalidade de sugestão de modo de câmera:
    obtém o mapa de modos, exibe as opções, valida a escolha do
    usuário e exibe a recomendação correspondente.
    """
    cabecalho("Sugestão de Modo de Câmera")

    mapa_modos = obter_mapa_modos()
    exibir_opcoes_cenario()
    opcao = solicitar_opcao_cenario(mapa_modos)

    modo, dica = mapa_modos[opcao]
    exibir_recomendacao(modo, dica)

    input("\n  Pressione ENTER para voltar ao menu principal...")


# ============================================================
#  FUNCIONALIDADE 2 — Registro de Fotos
# ============================================================

def obter_contextos_validos():
    """
    Retorna a lista de contextos aceitos para uma foto.
    Retorno:
        list: contextos válidos.
    """
    return ["aula", "evento", "lazer", "projeto", "outro"]


def exibir_submenu_fotos():
    """Imprime o submenu de registro de fotos."""
    print("\n  [1] Registrar nova foto")
    print("  [2] Ver histórico completo")
    print("  [3] Filtrar fotos por contexto")
    print("  [4] Voltar ao menu principal")
    linha()


def validar_descricao(descricao):
    """
    Valida se a descrição informada não está vazia.
    Parâmetro:
        descricao (str): texto digitado pelo usuário.
    Retorno:
        bool: True se válida (não vazia), False caso contrário.
    """
    return bool(descricao.strip())


def solicitar_descricao():
    """
    Pede repetidamente a descrição da foto até que seja válida.
    Retorno:
        str: descrição validada.
    """
    while True:
        descricao = input("  Descrição da foto: ").strip()
        if validar_descricao(descricao):
            return descricao
        print("  ⚠️  A descrição não pode ser vazia!")


def validar_contexto(contexto, contextos_validos):
    """
    Valida se o contexto informado está entre os aceitos.
    Parâmetros:
        contexto (str): contexto digitado pelo usuário.
        contextos_validos (list): contextos aceitos.
    Retorno:
        bool: True se válido, False caso contrário.
    """
    return contexto in contextos_validos


def solicitar_contexto(contextos_validos):
    """
    Pede repetidamente o contexto da foto até que seja válido.
    Parâmetro:
        contextos_validos (list): contextos aceitos.
    Retorno:
        str: contexto validado.
    """
    print(f"\n  Contextos disponíveis: {', '.join(contextos_validos)}")
    while True:
        contexto = input("  Contexto: ").strip().lower()
        if validar_contexto(contexto, contextos_validos):
            return contexto
        print(f"  ⚠️  Contexto inválido! Escolha entre: {', '.join(contextos_validos)}")


def criar_foto(descricao, contexto, horario):
    """
    Cria e retorna o dicionário que representa uma foto.
    Parâmetros:
        descricao (str), contexto (str), horario (str)
    Retorno:
        dict: {"descricao": ..., "contexto": ..., "horario": ...}
    """
    return {
        "descricao": descricao,
        "contexto": contexto,
        "horario": horario,
    }


def adicionar_foto(lista_fotos, foto):
    """
    Adiciona uma foto à lista de histórico e retorna a lista atualizada.
    Parâmetros:
        lista_fotos (list): lista atual de fotos.
        foto (dict): foto a ser adicionada.
    Retorno:
        list: lista de fotos atualizada.
    """
    lista_fotos.append(foto)
    return lista_fotos


def exibir_foto_registrada(foto):
    """
    Exibe a confirmação de uma foto recém-registrada.
    Parâmetro:
        foto (dict): dados da foto registrada.
    """
    print(f"\n  ✅  Foto registrada com sucesso!")
    print(f"  📌  Descrição : {foto['descricao']}")
    print(f"  📌  Contexto  : {foto['contexto']}")
    print(f"  📌  Horário   : {foto['horario']}")
    linha()


def registrar_nova_foto(lista_fotos, contextos_validos):
    """
    Coleta os dados de uma nova foto, cria o registro e o
    adiciona à lista de histórico.
    Parâmetros:
        lista_fotos (list): lista de fotos a ser atualizada.
        contextos_validos (list): contextos aceitos.
    Retorno:
        list: lista de fotos atualizada.
    """
    cabecalho("Nova Foto")

    descricao = solicitar_descricao()
    contexto = solicitar_contexto(contextos_validos)
    horario = obter_horario_atual()

    foto = criar_foto(descricao, contexto, horario)
    lista_fotos = adicionar_foto(lista_fotos, foto)
    exibir_foto_registrada(foto)

    return lista_fotos


def exibir_historico(lista_fotos):
    """
    Exibe todas as fotos armazenadas no histórico.
    Parâmetro:
        lista_fotos (list): lista de fotos a exibir.
    """
    cabecalho("Histórico de Fotos")
    if not lista_fotos:
        print("\n  Nenhuma foto registrada ainda.")
    else:
        for i, f in enumerate(lista_fotos, start=1):
            print(f"\n  [{i}] {f['descricao']}")
            print(f"      Contexto : {f['contexto']}")
            print(f"      Horário  : {f['horario']}")
    linha()


def filtrar_fotos_por_contexto(lista_fotos, contexto):
    """
    Filtra e retorna as fotos que pertencem a um determinado contexto.
    Parâmetros:
        lista_fotos (list): lista completa de fotos.
        contexto (str): contexto usado como filtro.
    Retorno:
        list: fotos cujo contexto corresponde ao filtro.
    """
    return [f for f in lista_fotos if f["contexto"] == contexto]


def exibir_resultado_filtro(resultado, filtro):
    """
    Exibe o resultado de uma filtragem de fotos por contexto.
    Parâmetros:
        resultado (list): fotos encontradas.
        filtro (str): contexto usado na busca.
    """
    if not resultado:
        print(f"\n  Nenhuma foto encontrada com contexto '{filtro}'.")
    else:
        print(f"\n  📂  {len(resultado)} foto(s) encontrada(s):\n")
        for i, f in enumerate(resultado, start=1):
            print(f"  [{i}] {f['descricao']}  |  {f['horario']}")
    linha()


def filtrar_fotos_menu(lista_fotos, contextos_validos):
    """
    Coordena a filtragem de fotos por contexto: pede o filtro,
    aplica e exibe o resultado.
    Parâmetros:
        lista_fotos (list): lista completa de fotos.
        contextos_validos (list): contextos aceitos (para exibição).
    """
    cabecalho("Filtrar por Contexto")
    print(f"  Contextos disponíveis: {', '.join(contextos_validos)}")
    filtro = input("  Digite o contexto desejado: ").strip().lower()

    resultado = filtrar_fotos_por_contexto(lista_fotos, filtro)
    exibir_resultado_filtro(resultado, filtro)


def registrar_foto():
    """
    Orquestra o submenu de registro de fotos: registrar nova foto,
    ver histórico completo e filtrar por contexto.
    Regra de negócio: cada foto precisa de descrição e contexto;
    o histórico fica armazenado em lista durante a sessão.
    """
    cabecalho("Registro de Fotos")
    contextos_validos = obter_contextos_validos()

    global historico_fotos

    while True:
        exibir_submenu_fotos()
        sub = input("  Escolha uma opção: ").strip()

        if sub == "1":
            historico_fotos = registrar_nova_foto(historico_fotos, contextos_validos)
        elif sub == "2":
            exibir_historico(historico_fotos)
        elif sub == "3":
            filtrar_fotos_menu(historico_fotos, contextos_validos)
        elif sub == "4":
            break
        else:
            print("  ⚠️  Opção inválida! Digite um número de 1 a 4.")


# ============================================================
#  FUNCIONALIDADE 3 — Avaliação de Qualidade da Foto
# ============================================================

def obter_criterios():
    """
    Retorna o dicionário de critérios de avaliação e suas perguntas.
    Retorno:
        dict: {critério: pergunta}
    """
    return {
        "Luminosidade": "A foto está bem iluminada?",
        "Estabilidade": "A foto está nítida (sem tremidos)?",
        "Foco": "O sujeito principal está em foco?",
    }


def validar_nota(nota):
    """
    Valida se a nota está dentro do intervalo permitido (1 a 10).
    Parâmetro:
        nota (int): nota a ser validada.
    Retorno:
        bool: True se estiver entre 1 e 10, False caso contrário.
    """
    return 1 <= nota <= 10


def solicitar_nota(criterio, pergunta):
    """
    Pede repetidamente uma nota (1-10) para um critério, tratando
    valores não numéricos e fora do intervalo.
    Parâmetros:
        criterio (str): nome do critério avaliado.
        pergunta (str): texto da pergunta exibida ao usuário.
    Retorno:
        int: nota validada.
    """
    while True:
        try:
            nota = int(input(f"  {pergunta} [{criterio}] (1-10): ").strip())
            if validar_nota(nota):
                return nota
            print("  ⚠️  Digite um valor entre 1 e 10.")
        except ValueError:
            print("  ⚠️  Entrada inválida! Digite apenas números inteiros.")


def coletar_pontuacoes(criterios):
    """
    Percorre os critérios e coleta a nota de cada um.
    Parâmetro:
        criterios (dict): {critério: pergunta}
    Retorno:
        dict: {critério: nota}
    """
    pontuacoes = {}
    for criterio, pergunta in criterios.items():
        pontuacoes[criterio] = solicitar_nota(criterio, pergunta)
    return pontuacoes


def calcular_media(pontuacoes):
    """
    Calcula a média das notas informadas.
    Parâmetro:
        pontuacoes (dict): {critério: nota}
    Retorno:
        float: média das notas.
    """
    return sum(pontuacoes.values()) / len(pontuacoes)


def classificar_qualidade(media):
    """
    Classifica a qualidade da foto com base na média e retorna
    a classificação junto com uma sugestão de melhoria.
    Regra de negócio: pontuação máxima = 10.
    Parâmetro:
        media (float): média das notas.
    Retorno:
        tuple: (classificacao (str), sugestao (str))
    """
    if media >= 8:
        return ("🌟 Excelente",
                "Sua foto está ótima! Continue explorando os modos avançados do JOVI.")
    elif media >= 6:
        return ("👍 Boa",
                "Foto satisfatória! Pequenos ajustes de luz ou foco podem melhorá-la.")
    elif media >= 4:
        return ("😐 Regular",
                "Tente melhorar a iluminação e mantenha o celular mais estável.")
    else:
        return ("❌ Precisa melhorar",
                "Busque um ambiente com mais luz e use o modo automático para ajuda.")


def criar_avaliacao(pontuacoes, media, classificacao):
    """
    Cria e retorna o dicionário que representa uma avaliação.
    Parâmetros:
        pontuacoes (dict), media (float), classificacao (str)
    Retorno:
        dict: avaliação formatada.
    """
    return {
        "pontuacoes": pontuacoes,
        "media": round(media, 1),
        "classificacao": classificacao,
    }


def adicionar_avaliacao(lista_avaliacoes, avaliacao):
    """
    Adiciona uma avaliação à lista global e retorna a lista atualizada.
    Parâmetros:
        lista_avaliacoes (list): lista atual de avaliações.
        avaliacao (dict): avaliação a ser adicionada.
    Retorno:
        list: lista de avaliações atualizada.
    """
    lista_avaliacoes.append(avaliacao)
    return lista_avaliacoes


def exibir_resultado_avaliacao(pontuacoes, media, classificacao, sugestao):
    """
    Exibe o resultado final da avaliação de qualidade.
    Parâmetros:
        pontuacoes (dict), media (float), classificacao (str), sugestao (str)
    """
    linha()
    print(f"\n  📊  Resultado da Avaliação:\n")
    for criterio, nota in pontuacoes.items():
        print(f"      {criterio:<15}: {nota}/10")
    print(f"\n  Média final   : {media:.1f}/10")
    print(f"  Classificação : {classificacao}")
    print(f"\n  💡  Sugestão  : {sugestao}")
    linha()


def avaliar_foto():
    """
    Orquestra a avaliação de qualidade de uma foto: coleta as
    notas por critério, calcula a média, classifica o resultado
    e armazena a avaliação na lista global.
    """
    cabecalho("Avaliação de Qualidade da Foto")
    print("\n  Responda as perguntas abaixo de 1 (péssimo) a 10 (ótimo).\n")

    global avaliacoes

    criterios = obter_criterios()
    pontuacoes = coletar_pontuacoes(criterios)
    media = calcular_media(pontuacoes)
    classificacao, sugestao = classificar_qualidade(media)

    avaliacao = criar_avaliacao(pontuacoes, media, classificacao)
    avaliacoes = adicionar_avaliacao(avaliacoes, avaliacao)

    exibir_resultado_avaliacao(pontuacoes, media, classificacao, sugestao)

    input("\n  Pressione ENTER para voltar ao menu principal...")


# ============================================================
#  MENU PRINCIPAL
# ============================================================

def exibir_menu_principal():
    """Imprime as opções do menu principal."""
    print(f"\n  Olá! Bem-vindo ao JOVI CamAssist 📷")
    print(f"  Seu assistente inteligente de câmera para estudantes.\n")
    print("  [1] Sugestão de Modo de Câmera")
    print("  [2] Registro de Fotos")
    print("  [3] Avaliação de Qualidade da Foto")
    print("  [0] Sair")
    linha()


def executar_opcao(opcao):
    """
    Executa a funcionalidade correspondente à opção escolhida.
    Parâmetro:
        opcao (str): opção digitada pelo usuário.
    Retorno:
        bool: False se o usuário optou por sair, True caso contrário.
    """
    if opcao == "1":
        sugerir_modo()
    elif opcao == "2":
        registrar_foto()
    elif opcao == "3":
        avaliar_foto()
    elif opcao == "0":
        linha()
        print("\n  Obrigado por usar o JOVI CamAssist!")
        print("  Boas fotos e bons estudos! 🚀")
        linha()
        return False
    else:
        print("\n  ⚠️  Opção inválida! Digite 0, 1, 2 ou 3.\n")

    return True


def menu_principal():
    """
    Exibe o menu principal e gerencia a navegação entre as
    funcionalidades. O loop continua até o usuário escolher sair.
    """
    continuar = True
    while continuar:
        cabecalho("Menu Principal")
        exibir_menu_principal()
        opcao = input("  Escolha uma opção: ").strip()
        continuar = executar_opcao(opcao)


# ============================================================
#  PONTO DE ENTRADA
# ============================================================

if __name__ == "__main__":
    menu_principal()
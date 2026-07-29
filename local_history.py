"""Módulo de leitura de História de Pouso Alegre e Geografia Urbana.

O conteúdo prioriza Prefeitura, IBGE e documentos técnicos municipais. As
narrativas sobre a ocupação inicial são apresentadas como tradição quando as
fontes não permitem tratá-las como fato documental único.
"""

from __future__ import annotations

from typing import Any


HISTORY_SOURCES = [
    {
        "id": "prefeitura-historia",
        "title": "Prefeitura — A História de Pouso Alegre",
        "url": "https://pousoalegre.mg.gov.br/pagina-site-submenu/28",
        "use": "Narrativa histórica oficial do município, origem do povoado, nomes e marcos políticos.",
    },
    {
        "id": "ibge-historico",
        "title": "IBGE Cidades — História e formação administrativa",
        "url": "https://cidades.ibge.gov.br/brasil/mg/pouso-alegre/historico",
        "use": "Linha do tempo histórica, formação administrativa, distritos e alterações territoriais.",
    },
    {
        "id": "ibge-panorama",
        "title": "IBGE Cidades e Estados — Pouso Alegre",
        "url": "https://www.ibge.gov.br/cidades-e-estados/mg/pouso-alegre.html",
        "use": "Área, população, densidade, gentílico e indicadores oficiais.",
    },
    {
        "id": "prefeitura-formacao",
        "title": "Prefeitura — Formação Administrativa",
        "url": "https://pousoalegre.mg.gov.br/pagina-site-submenu/29",
        "use": "Datas de distrito, vila, instalação municipal e cidade.",
    },
    {
        "id": "prefeitura-infra",
        "title": "Prefeitura — Infraestrutura",
        "url": "https://pousoalegre.mg.gov.br/pagina-site-submenu/33",
        "use": "Infraestrutura urbana e função regional em saúde, educação e logística.",
    },
    {
        "id": "plano-diretor",
        "title": "Prefeitura — Plano Diretor",
        "url": "https://pousoalegre.mg.gov.br/pagina-site-submenu/87",
        "use": "Política de desenvolvimento, expansão urbana e ordenamento territorial.",
    },
    {
        "id": "mobilidade",
        "title": "Plano de Mobilidade — Leitura técnica",
        "url": "https://mobilidade.pousoalegre.mg.gov.br/wp-content/uploads/2025/08/Relatorio-01-%E2%80%93-Leitura-tecnica-dos-Dados-Secundarios.pdf",
        "use": "Estrutura urbana, cursos d'água, circulação, expansão e desafios de mobilidade.",
    },
    {
        "id": "turismo",
        "title": "Prefeitura — Turismo e patrimônio",
        "url": "https://pousoalegre.mg.gov.br/pagina-site-submenu/34",
        "use": "Referências culturais, Teatro Municipal, Museu Tuany Toledo e patrimônio local.",
    },
]


HISTORY_OVERVIEW = {
    "title": "Da passagem do Mandu ao polo regional",
    "lead": (
        "Pouso Alegre nasceu da combinação entre posição geográfica, caminhos de circulação, "
        "atividades ligadas à mineração no Sul de Minas, organização religiosa e conquista gradual "
        "de autonomia administrativa. A cidade atual ainda expressa essa lógica: é ponto de conexão, "
        "concentra serviços e indústria e organiza fluxos de uma região maior que seu próprio território."
    ),
    "exam_method": (
        "Para a prova, estude em três camadas: primeiro a ordem dos acontecimentos; depois a causa e "
        "a consequência de cada marco; por fim, conecte história, rios, expansão urbana, economia, "
        "mobilidade, patrimônio e serviços públicos."
    ),
    "source_warning": (
        "As fontes usam expressões como “conta-se”, “segundo a tradição” e “teria sido” ao tratar dos "
        "primeiros moradores e da origem do nome. Isso indica tradição histórica, não certeza documental. "
        "Quando a questão citar uma fonte específica, responda conforme a narrativa indicada por ela."
    ),
}


HISTORY_READING_PLAN = [
    {
        "session": "Leitura 1",
        "duration": "35–45 min",
        "goal": "Entender a formação do povoado",
        "chapters": ["Antes do núcleo urbano", "Mandu, mineração e caminhos", "Capela, povoado e novo nome"],
        "task": "Explique em voz alta por que circulação, ouro, rio e religião ajudaram a fixar população.",
    },
    {
        "session": "Leitura 2",
        "duration": "35–45 min",
        "goal": "Dominar a linha político-administrativa",
        "chapters": ["Distrito, vila e cidade", "Imprensa e vida política", "Mudanças territoriais"],
        "task": "Reproduza sem consultar: 1810 → 1831 → 1832 → 1848 → 1976.",
    },
    {
        "session": "Leitura 3",
        "duration": "40–50 min",
        "goal": "Compreender a cidade atual",
        "chapters": ["Rios, relevo e ambiente", "Expansão e geografia urbana", "Polo regional e patrimônio"],
        "task": "Relacione crescimento populacional com moradia, trânsito, drenagem, saneamento e serviços.",
    },
    {
        "session": "Fixação",
        "duration": "30–40 min",
        "goal": "Transformar leitura em ponto",
        "chapters": ["Linha do tempo", "Glossário", "Questões comentadas"],
        "task": "Faça 20 questões da matéria e registre por que cada alternativa errada está incorreta.",
    },
]


HISTORY_TIMELINE = [
    {
        "date": "c. 1596",
        "title": "Devassamento do Alto Sapucaí",
        "text": "O histórico reunido pelo IBGE situa por volta de 1596 a entrada de bandeirantes paulistas no Alto Sapucaí.",
        "kind": "Contexto regional",
    },
    {
        "date": "1601",
        "title": "Expedição de D. Francisco de Souza",
        "text": "A expedição passou pela região acompanhada do naturalista alemão Glimmer, segundo o registro histórico do IBGE.",
        "kind": "Contexto regional",
    },
    {
        "date": "1745–1755",
        "title": "Mineração, caminhos e Registro do Mandu",
        "text": "A exploração das minas de Santana e a circulação entre Minas e São Paulo favoreceram o povoado. Por volta de 1755, um posto fiscal controlava o trânsito do ouro.",
        "kind": "Economia e circulação",
    },
    {
        "date": "1789–1802",
        "title": "Capela e organização religiosa",
        "text": "A ideia da capela aparece em 1789. As fontes registram celebração religiosa em 1795 e bênção da capela possivelmente em 1802.",
        "kind": "Formação do núcleo",
    },
    {
        "date": "1797",
        "title": "Denominação Pouso Alegre",
        "text": "A tradição associa o novo nome à passagem do governador D. Bernardo José de Lorena e à impressão positiva causada pela paisagem.",
        "kind": "Identidade",
    },
    {
        "date": "06/11/1810",
        "title": "Criação do distrito",
        "text": "Alvará criou o distrito de Pouso Alegre, marco da organização administrativa e religiosa local.",
        "kind": "Administração",
    },
    {
        "date": "1830",
        "title": "Pregoeiro Constitucional",
        "text": "O Padre José Bento e seu coadjutor fundaram um jornal de grande importância política, pioneiro no Sul de Minas.",
        "kind": "Política e imprensa",
    },
    {
        "date": "13/10/1831",
        "title": "Elevação à vila",
        "text": "Pouso Alegre foi desmembrada de Campanha e elevada à categoria de vila.",
        "kind": "Autonomia",
    },
    {
        "date": "07/05/1832",
        "title": "Instalação da vila",
        "text": "A autonomia municipal ganhou funcionamento efetivo. No mesmo ano, o pelourinho simbolizou a nova condição.",
        "kind": "Autonomia",
    },
    {
        "date": "19/10/1848",
        "title": "Elevação à cidade",
        "text": "A Lei Provincial nº 443 elevou Pouso Alegre à condição de cidade.",
        "kind": "Administração",
    },
    {
        "date": "1849–1857",
        "title": "Nova matriz",
        "text": "A construção começou em 1849 e a matriz foi benzida em 1857; mais tarde, a tradição religiosa local se ligaria à condição episcopal.",
        "kind": "Patrimônio",
    },
    {
        "date": "13/05/1976",
        "title": "Distrito de São José do Pântano",
        "text": "A Lei Estadual nº 6.769 criou o distrito e o anexou a Pouso Alegre.",
        "kind": "Território",
    },
    {
        "date": "23/09/2021",
        "title": "Plano Diretor vigente",
        "text": "A Lei Municipal nº 6.476 instituiu o Plano Diretor, instrumento central de desenvolvimento e expansão urbana.",
        "kind": "Planejamento",
    },
    {
        "date": "2022–2025",
        "title": "Município de porte regional",
        "text": "O Censo 2022 registrou 152.212 habitantes; a estimativa do IBGE para 2025 é de 162.133 pessoas.",
        "kind": "Demografia",
    },
]


HISTORY_CHAPTERS = [
    {
        "id": "origens",
        "number": 1,
        "title": "Antes do núcleo urbano",
        "summary": "O território primeiro aparece como zona de passagem e exploração do Alto Sapucaí.",
        "paragraphs": [
            (
                "O histórico do IBGE liga o começo da narrativa regional ao avanço de bandeirantes pelo "
                "Alto Sapucaí, por volta de 1596. Em 1601, uma expedição de D. Francisco de Souza teria "
                "atravessado a região com o naturalista alemão Glimmer. Essas datas não significam que já "
                "existisse uma cidade; elas situam a incorporação do território às rotas coloniais."
            ),
            (
                "No fim do século XVI já circulavam informações sobre ouro no Alto Rio Verde e no Alto "
                "Sapucaí. A busca mineral produziu deslocamentos, reconhecimento de caminhos e pontos de "
                "parada. Assim, o conceito inicial mais importante é passagem: antes de ser núcleo urbano, "
                "a área integrava uma rede de circulação."
            ),
            (
                "As narrativas sobre o primeiro morador não são uniformes. O histórico municipal menciona "
                "Antônio de Araújo Lobato e a posterior ocupação por João da Silva; o registro histórico do "
                "IBGE apresenta João da Silva como figura tradicional ligada às margens do Mandu. Para a "
                "prova, observe a fonte citada e não transforme tradição em certeza arqueológica."
            ),
        ],
        "key_points": ["Alto Sapucaí", "bandeirantes", "1596 e 1601", "território de passagem", "tradição histórica"],
        "exam_alert": "Exploração da região não equivale à fundação formal do município.",
        "sources": ["prefeitura-historia", "ibge-historico"],
    },
    {
        "id": "mandu",
        "number": 2,
        "title": "Mandu, mineração e caminhos",
        "summary": "O crescimento ocorreu porque caminhos e fiscalização do ouro aproximaram Minas e São Paulo.",
        "paragraphs": [
            (
                "A descoberta das minas de Santana do Sapucaí impulsionou o núcleo conhecido como Matosinho "
                "do Mandu. O povoado se inseria em caminhos que conectavam áreas mineradoras, outras localidades "
                "sul-mineiras e a direção de São Paulo. A posição de passagem favorecia abastecimento, pouso, "
                "troca e fixação de moradores."
            ),
            (
                "Por volta de 1755, o Mandu passou a abrigar um Registro, isto é, um posto fiscal. Sua função "
                "era controlar o trânsito do ouro, combater o desvio clandestino e permitir a cobrança devida "
                "à Coroa. A banca pode trocar a finalidade do posto por defesa militar, culto religioso ou "
                "administração municipal; essas alternativas estariam erradas."
            ),
            (
                "O Rio Mandu aparece em duas dimensões: como referência territorial que nomeou o povoado e "
                "como elemento de circulação e ocupação. Na cidade contemporânea, ele também deve ser entendido "
                "como curso d'água urbano, relacionado a drenagem, planície de inundação, travessias e mobilidade."
            ),
        ],
        "key_points": ["Matosinho do Mandu", "minas de Santana", "Registro fiscal", "caminhos", "Rio Mandu"],
        "exam_alert": "O Registro do Mandu tinha finalidade fiscal ligada ao ouro.",
        "sources": ["prefeitura-historia", "ibge-historico", "mobilidade"],
    },
    {
        "id": "capela-nome",
        "number": 3,
        "title": "Capela, povoado e novo nome",
        "summary": "Religião, doação de terras e identidade local consolidaram o núcleo populacional.",
        "paragraphs": [
            (
                "A formação de muitos povoados coloniais ocorreu ao redor de uma capela. Em Pouso Alegre, o "
                "histórico registra a mobilização pela capela dedicada ao Senhor Bom Jesus de Matozinhos e "
                "a participação de moradores na construção. As datas variam conforme o evento considerado: "
                "ideia e doação, primeira celebração e bênção formal não são necessariamente o mesmo fato."
            ),
            (
                "O IBGE registra a tradição de uma primeira missa em 1795 e também informa que a capela pode "
                "ter sido benta em 1802. Essa aparente diferença serve como lição de leitura histórica: não "
                "some fatos distintos em uma única 'data de fundação' sem observar o que cada data representa."
            ),
            (
                "Em 1797, a passagem do governador D. Bernardo José de Lorena, Conde de Sarzedas, ficou associada "
                "à adoção do nome Pouso Alegre. A narrativa afirma que a paisagem e os horizontes teriam inspirado "
                "a nova denominação. Como a fonte usa linguagem de tradição, a resposta segura é associar 1797, "
                "o governador e a mudança de nome, sem apresentar o episódio como transcrição documental literal."
            ),
        ],
        "key_points": ["Senhor Bom Jesus", "capela", "1795", "1802", "D. Bernardo José de Lorena", "1797"],
        "exam_alert": "Primeira missa, bênção da capela e elevação administrativa são acontecimentos diferentes.",
        "sources": ["prefeitura-historia", "ibge-historico"],
    },
    {
        "id": "administracao",
        "number": 4,
        "title": "Distrito, vila e cidade",
        "summary": "A autonomia veio em etapas; cada categoria possui significado próprio.",
        "paragraphs": [
            (
                "Em 6 de novembro de 1810, Pouso Alegre foi criada como distrito. Distrito é uma divisão "
                "administrativa; esse marco não representa ainda autonomia municipal plena. Por isso, é incorreto "
                "afirmar que a cidade foi emancipada em 1810."
            ),
            (
                "O Decreto de 13 de outubro de 1831 elevou Pouso Alegre à categoria de vila, desmembrando-a de "
                "Campanha. A instalação ocorreu em 7 de maio de 1832. A vila representa o momento decisivo da "
                "autonomia municipal, enquanto a instalação corresponde à organização prática das instituições."
            ),
            (
                "Em 19 de outubro de 1848, a Lei Provincial nº 443 elevou a sede à condição de cidade. A ordem "
                "que deve ficar automática é: distrito em 1810; vila em 1831; instalação em 1832; cidade em 1848. "
                "A banca pode embaralhar datas ou trocar o instrumento legal."
            ),
        ],
        "key_points": ["06/11/1810", "13/10/1831", "07/05/1832", "19/10/1848", "Lei Provincial nº 443"],
        "exam_alert": "Vila e cidade não são sinônimos; a autonomia municipal se relaciona à vila.",
        "sources": ["prefeitura-formacao", "ibge-historico"],
    },
    {
        "id": "politica-imprensa",
        "number": 5,
        "title": "Imprensa e vida política",
        "summary": "Pouso Alegre participou da circulação de ideias políticas do Império.",
        "paragraphs": [
            (
                "O Padre José Bento Leite Ferreira de Melo tornou-se figura central da vida local. Em 1830, com "
                "o padre João Dias de Quadros Aranha, fundou o Pregoeiro Constitucional, apontado pelo IBGE como "
                "o primeiro jornal do Sul de Minas e o quinto da Província."
            ),
            (
                "Nas oficinas do jornal foi impresso um projeto de reforma constitucional conhecido como "
                "Constituição de Pouso Alegre. O ponto de prova não é confundi-lo com a Constituição nacional "
                "efetivamente promulgada: trata-se de um projeto político ligado às disputas do Período Regencial."
            ),
            (
                "Em 1832, o pelourinho foi levantado no Largo da Alegria como símbolo da autonomia. Em 1842, "
                "durante conflitos que atingiram Minas e São Paulo, Pouso Alegre enviou contingente legalista "
                "ao combate de Baependi. Esses episódios mostram que a história municipal se conectava à política "
                "provincial e imperial."
            ),
        ],
        "key_points": ["Padre José Bento", "Pregoeiro Constitucional", "1830", "Constituição de Pouso Alegre", "1842"],
        "exam_alert": "A Constituição de Pouso Alegre foi um projeto político impresso na cidade, não uma constituição municipal.",
        "sources": ["ibge-historico"],
    },
    {
        "id": "territorio",
        "number": 6,
        "title": "Mudanças territoriais e distritos",
        "summary": "O território municipal já abrangeu áreas que depois se tornaram outros municípios.",
        "paragraphs": [
            (
                "Após a elevação à cidade, vários distritos foram incorporados ao município. Entre eles aparecem "
                "Carmo da Borda da Mata, Nossa Senhora da Conceição da Estiva, Retiro e São José do Congonhal. "
                "A composição territorial mudou com emancipações e transferências posteriores."
            ),
            (
                "Borda da Mata foi desmembrada em 1923; Estiva tornou-se município em 1948. Congonhal e Senador "
                "José Bento deixaram a composição de Pouso Alegre em 1953. O objetivo não é decorar todas as leis "
                "num primeiro contato, mas compreender que o território atual é resultado de sucessivos recortes."
            ),
            (
                "A Lei Estadual nº 6.769, de 13 de maio de 1976, criou São José do Pântano e o anexou a Pouso "
                "Alegre. A divisão territorial atual inclui o distrito-sede e São José do Pântano, mantendo uma "
                "relação entre áreas urbanas, rurais, produção agrícola e circulação regional."
            ),
        ],
        "key_points": ["mudança territorial", "Borda da Mata", "Estiva", "Congonhal", "São José do Pântano", "1976"],
        "exam_alert": "Distrito pertence a um município; não deve ser confundido automaticamente com bairro ou município independente.",
        "sources": ["ibge-historico"],
    },
    {
        "id": "ambiente",
        "number": 7,
        "title": "Rios, relevo e ambiente",
        "summary": "A geografia física ajuda a explicar ocupação, mobilidade e risco urbano.",
        "paragraphs": [
            (
                "Rio Mandu e Rio Sapucaí-Mirim são cursos d'água estruturantes do território. Documentos técnicos "
                "municipais indicam que eles atravessam a cidade e se relacionam com o sistema da bacia do Sapucaí. "
                "O nome Mandu, portanto, não é apenas lembrança histórica: continua materialmente presente."
            ),
            (
                "O relevo regional varia de ondulado a montanhoso, enquanto os vales associados aos rios formam "
                "áreas mais planas. Planícies fluviais tendem a estar sujeitas a inundações; impermeabilização do "
                "solo e ocupação inadequada podem aumentar escoamento superficial e risco de alagamentos."
            ),
            (
                "A cobertura vegetal regional se vincula ao domínio da Mata Atlântica, embora a urbanização e o "
                "uso agropecuário tenham transformado a paisagem. Questões de geografia urbana podem pedir a conexão "
                "entre ambiente físico, drenagem, expansão da mancha urbana e planejamento."
            ),
        ],
        "key_points": ["Rio Mandu", "Sapucaí-Mirim", "bacia do Sapucaí", "planície de inundação", "Mata Atlântica"],
        "exam_alert": "Rio e relevo não são temas isolados: condicionam ocupação, travessias e drenagem.",
        "sources": ["mobilidade"],
    },
    {
        "id": "urbano",
        "number": 8,
        "title": "Expansão e geografia urbana",
        "summary": "Crescimento urbano exige coordenação de uso do solo, mobilidade, habitação e saneamento.",
        "paragraphs": [
            (
                "A geografia urbana estuda como moradia, comércio, indústria, serviços, vias, equipamentos e áreas "
                "ambientais se distribuem. Quando a cidade se expande, surgem novas demandas por água, esgoto, "
                "drenagem, coleta, iluminação, escolas, saúde, transporte e segurança."
            ),
            (
                "O Plano Diretor de Pouso Alegre foi instituído pela Lei Municipal nº 6.476/2021. Ele orienta "
                "desenvolvimento e expansão urbana, uso e ocupação do solo e atuação pública e privada. Não é apenas "
                "um mapa de ruas: organiza diretrizes para a função social da cidade e do território."
            ),
            (
                "Mobilidade urbana não significa apenas circulação de automóveis. Inclui pedestres, transporte "
                "coletivo, bicicletas, acessibilidade, cargas, segurança viária e integração entre bairros e "
                "centralidades. Rios, rodovias e expansão descontínua podem criar barreiras e exigir travessias."
            ),
        ],
        "key_points": ["uso do solo", "Plano Diretor", "mobilidade", "saneamento", "acessibilidade", "expansão urbana"],
        "exam_alert": "Obra viária isolada não resolve, sozinha, um problema urbano sistêmico.",
        "sources": ["plano-diretor", "mobilidade", "prefeitura-infra"],
    },
    {
        "id": "perfil-atual",
        "number": 9,
        "title": "População e papel regional",
        "summary": "A cidade concentra pessoas, empregos, serviços e fluxos de municípios vizinhos.",
        "paragraphs": [
            (
                "O IBGE informa área territorial de 542,797 km², população de 152.212 pessoas no Censo 2022 e "
                "densidade de 280,43 habitantes por km². A estimativa de 2025 alcança 162.133 habitantes. Números "
                "populacionais devem sempre ser acompanhados do ano de referência."
            ),
            (
                "Pouso Alegre atua como polo regional por combinar comércio, indústria, logística, educação e "
                "saúde. Sua influência é percebida quando moradores de outros municípios se deslocam para trabalhar, "
                "estudar, utilizar serviços médicos, comprar ou acessar conexões de transporte."
            ),
            (
                "As rodovias e a proximidade com grandes centros favorecem logística e localização industrial. "
                "Esse dinamismo também amplia trânsito, demanda habitacional, valorização do solo, deslocamentos "
                "pendulares e necessidade de serviços públicos. Desenvolvimento econômico e desafio urbano crescem juntos."
            ),
        ],
        "key_points": ["542,797 km²", "Censo 2022", "estimativa 2025", "polo regional", "indústria", "serviços", "logística"],
        "exam_alert": "Nunca compare população de anos diferentes como se fossem o mesmo indicador.",
        "sources": ["ibge-panorama", "prefeitura-infra"],
    },
    {
        "id": "patrimonio",
        "number": 10,
        "title": "Patrimônio, memória e atuação municipal",
        "summary": "Patrimônio liga identidade coletiva, espaço urbano e dever de proteção.",
        "paragraphs": [
            (
                "A construção da nova matriz começou em 1849 e foi benzida em 1857. A transformação posterior da "
                "paisagem religiosa e institucional mostra como edifícios também registram mudanças históricas. "
                "O patrimônio não se limita à antiguidade: depende de valor cultural reconhecido e proteção."
            ),
            (
                "A Prefeitura destaca espaços como o Teatro Municipal, tombado como patrimônio histórico local "
                "em 1999, e o Museu Histórico Municipal Tuany Toledo, voltado à preservação e comunicação da memória. "
                "Praças, arquivos, acervos, festas e saberes também podem integrar referências culturais."
            ),
            (
                "Para a Guarda Civil Municipal, conhecer patrimônio e dinâmica urbana ajuda na proteção preventiva "
                "de bens, serviços, instalações, espaços públicos e eventos. Esse conhecimento não amplia competências "
                "por conta própria; ele melhora diagnóstico, prevenção e articulação com órgãos responsáveis."
            ),
        ],
        "key_points": ["matriz", "Teatro Municipal", "Museu Tuany Toledo", "tombamento", "memória", "proteção preventiva"],
        "exam_alert": "Patrimônio material e imaterial são diferentes, mas ambos participam da identidade coletiva.",
        "sources": ["ibge-historico", "turismo"],
    },
]


URBAN_CONTEXT = [
    {
        "title": "Centralidade",
        "definition": "Concentração de comércio, serviços, equipamentos e fluxos em determinados pontos.",
        "local_connection": "Ajuda a entender por que Pouso Alegre atrai deslocamentos de municípios vizinhos.",
    },
    {
        "title": "Conurbação",
        "definition": "Continuidade física entre manchas urbanas de municípios distintos.",
        "local_connection": "Não é sinônimo de influência regional; duas cidades podem ter relação intensa sem formar uma mancha contínua.",
    },
    {
        "title": "Deslocamento pendular",
        "definition": "Viagem frequente entre município de residência e local de trabalho ou estudo.",
        "local_connection": "É comum em polos regionais com empregos, universidades, saúde e serviços especializados.",
    },
    {
        "title": "Uso do solo",
        "definition": "Distribuição territorial de moradia, comércio, indústria, serviços, equipamentos e preservação.",
        "local_connection": "O Plano Diretor orienta compatibilidade, densidade, expansão e infraestrutura.",
    },
    {
        "title": "Impermeabilização",
        "definition": "Cobertura do solo por pavimento e construções, reduzindo infiltração de água.",
        "local_connection": "Pode aumentar escoamento superficial e agravar alagamentos em áreas urbanas.",
    },
    {
        "title": "Mobilidade urbana",
        "definition": "Condições de deslocamento de pessoas e cargas por diferentes modos.",
        "local_connection": "Abrange pedestres, acessibilidade, ônibus, bicicletas, automóveis, cargas e segurança viária.",
    },
]


HISTORY_GLOSSARY = [
    ("Arraial", "Núcleo de povoamento ainda sem a autonomia político-administrativa de uma vila."),
    ("Freguesia", "Circunscrição religiosa que também teve importância administrativa no período colonial e imperial."),
    ("Distrito", "Divisão administrativa interna vinculada a um município."),
    ("Vila", "No período histórico, sede municipal com autonomia político-administrativa."),
    ("Cidade", "Título urbano concedido à sede; Pouso Alegre recebeu essa condição em 1848."),
    ("Registro", "Posto fiscal destinado a controlar circulação e tributação, especialmente do ouro."),
    ("Pelourinho", "Marco do poder municipal no período, associado à instalação e autonomia da vila."),
    ("Tombamento", "Instrumento jurídico de proteção de bem reconhecido por seu valor cultural."),
    ("Plano Diretor", "Instrumento básico da política de desenvolvimento e expansão urbana."),
    ("Mancha urbana", "Área territorial ocupada continuamente por usos urbanos."),
]


def _lesson(
    lesson_id: str,
    title: str,
    summary: str,
    study_points: list[str],
    reading_text: str,
    focus: list[str],
    memory_hook: str,
    quick_revision: list[str],
) -> dict[str, Any]:
    return {
        "id": lesson_id,
        "title": title,
        "summary": summary,
        "study_points": study_points,
        "reading_text": reading_text,
        "exam_focus": focus,
        "memory_hook": memory_hook,
        "quick_revision": quick_revision,
        "quiz": [],
        "connections": [],
    }


HISTORY_LESSONS = [
    _lesson(
        "histgeo-07",
        "Origens, caminhos e mineração",
        "A região passou de área de circulação a núcleo favorecido pelos caminhos e pelo controle do ouro.",
        ["Alto Sapucaí em 1596 e 1601", "Minas de Santana", "Matosinho do Mandu", "Registro fiscal por volta de 1755"],
        (
            "O início da narrativa histórica não é uma fundação pontual. Bandeirantes percorreram o Alto Sapucaí, "
            "e a busca por ouro abriu caminhos e pontos de parada. A exploração de Santana do Sapucaí fortaleceu "
            "Matosinho do Mandu. Por volta de 1755, um Registro fiscal controlava o ouro que circulava em direção "
            "a São Paulo. A posição de conexão explica o crescimento melhor que a simples memorização de nomes."
        ),
        ["1596/1601", "Santana", "Matosinho do Mandu", "Registro"],
        "Primeiro passagem, depois fiscalização e troca, então povoado.",
        ["Exploração regional não é fundação municipal.", "Registro era posto fiscal, não fortaleza."],
    ),
    _lesson(
        "histgeo-08",
        "Capela, povoado e nome Pouso Alegre",
        "A organização religiosa ajudou a consolidar o núcleo, e 1797 marca a tradição do novo nome.",
        ["João da Silva e tradição dos primeiros moradores", "Capela do Senhor Bom Jesus", "Datas 1795 e 1802", "D. Bernardo José de Lorena em 1797"],
        (
            "As fontes apresentam versões complementares sobre os primeiros moradores e usam linguagem de tradição. "
            "João da Silva é associado às margens do Mandu e ao terreno da capela. A primeira missa é situada em "
            "1795, enquanto a bênção da capela pode ter ocorrido em 1802. Em 1797, a passagem de D. Bernardo José "
            "de Lorena ficou ligada ao nome Pouso Alegre. Cada data corresponde a um acontecimento diferente."
        ),
        ["capela", "primeira missa", "1797", "origem do nome"],
        "Capela fixa o núcleo; 1797 fixa o nome.",
        ["Tradição não é certeza documental.", "Não confunda primeira missa com criação do distrito."],
    ),
    _lesson(
        "histgeo-09",
        "Distrito, vila, instalação e cidade",
        "Quatro marcos organizam a formação administrativa local.",
        ["Distrito em 1810", "Vila em 1831", "Instalação em 1832", "Cidade em 1848"],
        (
            "O distrito foi criado por Alvará de 6 de novembro de 1810. O Decreto de 13 de outubro de 1831 elevou "
            "Pouso Alegre a vila e a desmembrou de Campanha. A vila foi instalada em 7 de maio de 1832. A Lei "
            "Provincial nº 443, de 19 de outubro de 1848, elevou a sede à cidade. Distrito organiza; vila emancipa; "
            "instalação põe a autonomia em funcionamento; cidade altera a categoria da sede."
        ),
        ["1810", "1831", "1832", "1848", "Lei 443"],
        "10 distrito, 31 vila, 32 instala, 48 cidade.",
        ["Vila é o marco de autonomia.", "1848 é elevação à cidade."],
    ),
    _lesson(
        "histgeo-10",
        "Padre José Bento, imprensa e política",
        "A história local se conectou às disputas políticas do Império.",
        ["Pregoeiro Constitucional em 1830", "Constituição de Pouso Alegre", "Pelourinho em 1832", "Participação legalista em 1842"],
        (
            "Padre José Bento foi figura religiosa e política. Em 1830 participou da criação do Pregoeiro "
            "Constitucional, primeiro jornal do Sul de Minas segundo o histórico do IBGE. Suas oficinas imprimiram "
            "o projeto chamado Constituição de Pouso Alegre. Em 1832, o pelourinho simbolizou a autonomia municipal; "
            "em 1842, um contingente local participou do lado legalista em conflitos na região."
        ),
        ["José Bento", "jornal", "projeto constitucional", "1842"],
        "Pouso Alegre não só cresceu: também imprimiu e participou da política.",
        ["A Constituição de Pouso Alegre era projeto político.", "Pelourinho simbolizava autonomia municipal."],
    ),
    _lesson(
        "histgeo-11",
        "Território e São José do Pântano",
        "O mapa municipal atual resulta de incorporações e desmembramentos.",
        ["Distritos históricos", "Emancipação de Borda da Mata e Estiva", "Congonhal e Senador José Bento", "São José do Pântano em 1976"],
        (
            "O município já incluiu distritos que se tornaram outras unidades municipais. Borda da Mata foi "
            "desmembrada em 1923, Estiva em 1948, e alterações envolvendo Congonhal e Senador José Bento ocorreram "
            "em 1953. A Lei Estadual nº 6.769/1976 criou São José do Pântano e o anexou a Pouso Alegre. Isso mostra "
            "que limites administrativos mudam ao longo do tempo."
        ),
        ["formação territorial", "desmembramento", "1976", "São José do Pântano"],
        "O território de hoje é resultado de separações e novas anexações.",
        ["Distrito não é bairro.", "Mudança territorial não significa mudança do centro histórico."],
    ),
    _lesson(
        "histgeo-12",
        "Rios, relevo e expansão urbana",
        "Ambiente físico e urbanização precisam ser analisados juntos.",
        ["Mandu e Sapucaí-Mirim", "Vales e planícies de inundação", "Impermeabilização", "Drenagem e mobilidade"],
        (
            "Rio Mandu e Sapucaí-Mirim estruturam o território e criam referências, planícies, travessias e desafios "
            "de drenagem. O relevo regional combina áreas onduladas e montanhosas com vales mais planos. Quando a "
            "urbanização impermeabiliza o solo, a água escoa mais rapidamente. Ocupação, saneamento, drenagem, "
            "mobilidade e preservação ambiental precisam ser planejados de forma integrada."
        ),
        ["hidrografia", "inundação", "impermeabilização", "planejamento"],
        "O rio que explica o passado também condiciona a cidade atual.",
        ["Rio não é apenas limite cartográfico.", "Mobilidade inclui travessias e diferentes modos."],
    ),
    _lesson(
        "histgeo-13",
        "Perfil atual, polo regional e patrimônio",
        "População, serviços, indústria, logística e memória definem funções urbanas contemporâneas.",
        ["Dados do IBGE com ano de referência", "Polo de saúde, educação e comércio", "Indústria e logística", "Patrimônio material e memória"],
        (
            "O Censo 2022 registrou 152.212 habitantes e densidade de 280,43 hab/km²; a estimativa de 2025 é de "
            "162.133 pessoas, em área de 542,797 km². Pouso Alegre atrai fluxos regionais por saúde, educação, "
            "comércio, indústria e logística. O crescimento exige planejamento urbano e, ao mesmo tempo, proteção "
            "de referências como o Teatro Municipal, o Museu Tuany Toledo, praças, arquivos e tradições."
        ),
        ["IBGE", "polo regional", "fluxos", "patrimônio"],
        "Polo regional atrai fluxos; crescimento exige planejar e preservar.",
        ["Todo indicador precisa de ano.", "Influência regional não significa conurbação."],
    ),
]


HISTORY_FLASHCARDS = [
    ("pouso-alegre", "Pouso Alegre", "Qual era o nome histórico ligado ao primeiro núcleo?", "Matosinho do Mandu ou Arraial de Bom Jesus de Matozinhos do Mandu."),
    ("pouso-alegre", "Pouso Alegre", "Qual era a função do Registro do Mandu?", "Fiscalizar o trânsito do ouro, combater desvios e permitir a cobrança devida à Coroa."),
    ("pouso-alegre", "Pouso Alegre", "A que fato a tradição associa o nome Pouso Alegre?", "À passagem de D. Bernardo José de Lorena em 1797 e à impressão causada pela paisagem."),
    ("pouso-alegre", "Pouso Alegre", "Qual é a sequência administrativa principal?", "Distrito em 1810; vila em 1831; instalação em 1832; cidade em 1848."),
    ("pouso-alegre", "Pouso Alegre", "Qual lei elevou Pouso Alegre a cidade?", "Lei Provincial nº 443, de 19 de outubro de 1848."),
    ("pouso-alegre", "Pouso Alegre", "O que foi o Pregoeiro Constitucional?", "Jornal fundado em 1830, pioneiro no Sul de Minas e ligado ao Padre José Bento."),
    ("pouso-alegre", "Pouso Alegre", "O que foi a Constituição de Pouso Alegre?", "Um projeto de reforma constitucional do Império impresso nas oficinas do jornal local."),
    ("pouso-alegre", "Pouso Alegre", "Quando foi criado São José do Pântano?", "Em 13 de maio de 1976, pela Lei Estadual nº 6.769."),
    ("pouso-alegre", "Pouso Alegre", "Quais rios estruturam a leitura urbana local?", "Principalmente o Rio Mandu e o Rio Sapucaí-Mirim, integrados à bacia do Sapucaí."),
    ("pouso-alegre", "Pouso Alegre", "Por que impermeabilização influencia alagamentos?", "Porque reduz infiltração e aumenta o escoamento superficial da água."),
    ("pouso-alegre", "Pouso Alegre", "O que caracteriza um polo regional?", "A concentração de empregos, comércio, saúde, educação, serviços e conexões que atraem fluxos externos."),
    ("pouso-alegre", "Pouso Alegre", "Qual o cuidado ao memorizar população?", "Vincular sempre o valor ao ano e distinguir censo de estimativa."),
]


def _hq(
    qid: str,
    topic: str,
    question: str,
    options: tuple[str, str, str, str],
    answer: str,
    explanation: str,
    reference: str,
) -> dict[str, Any]:
    return {
        "id": qid,
        "subject": "História de Pouso Alegre e Geografia Urbana",
        "subject_slug": "historia-geografia",
        "lesson_id": "",
        "lesson_title": topic,
        "topic": topic,
        "level": "Estilo IBGP — contexto local",
        "question": question,
        "options": dict(zip(("a", "b", "c", "d"), options, strict=True)),
        "answer": answer,
        "explanation": explanation,
        "legal_reference": reference,
    }


HISTORY_QUESTIONS = [
    _hq("v16-hg-01", "Origens", "Os registros de passagem de bandeirantes pelo Alto Sapucaí, por volta de 1596, indicam principalmente:", ("a existência de uma prefeitura organizada", "o reconhecimento e a exploração regional antes da formação municipal", "a elevação imediata à cidade", "a criação do distrito de São José do Pântano"), "b", "A passagem situa a exploração regional; não corresponde à fundação formal de uma cidade.", "IBGE — Histórico de Pouso Alegre"),
    _hq("v16-hg-02", "Origens", "A expedição de D. Francisco de Souza, registrada em 1601, ajuda a compreender:", ("a inserção do Alto Sapucaí nas rotas de exploração", "a criação da Lei Provincial nº 443", "a instalação da vila em 1832", "a inauguração do Plano Diretor"), "a", "O episódio pertence ao contexto inicial de reconhecimento do território do Alto Sapucaí.", "IBGE — Histórico de Pouso Alegre"),
    _hq("v16-hg-03", "Mandu e mineração", "O desenvolvimento do núcleo de Matosinho do Mandu relaciona-se diretamente:", ("à mineração de carvão mineral", "às minas de Santana e aos caminhos de circulação", "à construção da BR-381 no século XVIII", "à criação de uma universidade colonial"), "b", "As minas de Santana e a circulação entre regiões contribuíram para o crescimento do povoado.", "Prefeitura — História de Pouso Alegre"),
    _hq("v16-hg-04", "Mandu e mineração", "O Registro do Mandu, instalado por volta de 1755, tinha como finalidade principal:", ("realizar cerimônias religiosas", "funcionar como fortaleza militar", "fiscalizar o trânsito do ouro e combater desvios", "organizar eleições municipais"), "c", "Registro era posto fiscal ligado ao controle e à tributação da circulação do ouro.", "Prefeitura — História de Pouso Alegre"),
    _hq("v16-hg-05", "Origem do nome", "A tradição histórica associa a denominação Pouso Alegre, em 1797, à passagem de:", ("Padre José Bento", "D. Bernardo José de Lorena", "D. Francisco de Souza", "Coronel Julião Meyer"), "b", "D. Bernardo José de Lorena, Conde de Sarzedas, é associado à sugestão do nome.", "Prefeitura e IBGE — Histórico local"),
    _hq("v16-hg-06", "Leitura de fontes", "Quando uma fonte histórica afirma “conta-se que” determinado episódio ocorreu, a leitura mais adequada é:", ("tratá-lo como lei vigente", "reconhecê-lo como tradição registrada pela fonte", "descartar todo o restante do texto", "considerá-lo prova arqueológica definitiva"), "b", "A expressão sinaliza tradição ou relato transmitido, devendo-se evitar certeza documental indevida.", "Método de leitura histórica"),
    _hq("v16-hg-07", "Formação administrativa", "O distrito de Pouso Alegre foi criado por Alvará em:", ("1797", "1810", "1831", "1848"), "b", "O Alvará de 6 de novembro de 1810 criou o distrito.", "Prefeitura/IBGE — Formação administrativa"),
    _hq("v16-hg-08", "Formação administrativa", "A elevação de Pouso Alegre à categoria de vila ocorreu em:", ("13 de outubro de 1831", "7 de maio de 1832", "19 de outubro de 1848", "13 de maio de 1976"), "a", "O Decreto de 13/10/1831 elevou Pouso Alegre a vila e a desmembrou de Campanha.", "IBGE — Formação administrativa"),
    _hq("v16-hg-09", "Formação administrativa", "A instalação da vila em 7 de maio de 1832 representa:", ("o início das rotas bandeirantes", "a organização efetiva da autonomia municipal conquistada como vila", "a elevação à cidade", "a criação do Plano Diretor"), "b", "Elevação jurídica e instalação prática são marcos relacionados, mas diferentes.", "IBGE — Formação administrativa"),
    _hq("v16-hg-10", "Formação administrativa", "Pouso Alegre foi elevada à condição de cidade por qual norma?", ("Lei Estadual nº 6.769/1976", "Lei Municipal nº 6.476/2021", "Lei Provincial nº 443/1848", "Decreto Federal nº 11.841/2023"), "c", "A Lei Provincial nº 443, de 19 de outubro de 1848, elevou a sede à cidade.", "IBGE — Formação administrativa"),
    _hq("v16-hg-11", "Linha do tempo", "Assinale a ordem cronológica correta:", ("cidade, distrito, vila, instalação", "distrito, vila, instalação, cidade", "vila, distrito, cidade, instalação", "instalação, distrito, vila, cidade"), "b", "A sequência é 1810 distrito, 1831 vila, 1832 instalação e 1848 cidade.", "Prefeitura/IBGE — Formação administrativa"),
    _hq("v16-hg-12", "Política e imprensa", "Fundado em 1830, o Pregoeiro Constitucional foi:", ("um posto fiscal de ouro", "um jornal de relevância política", "uma estrada provincial", "o primeiro Plano Diretor"), "b", "O jornal foi pioneiro no Sul de Minas e se ligou à atuação do Padre José Bento.", "IBGE — Histórico de Pouso Alegre"),
    _hq("v16-hg-13", "Política e imprensa", "A chamada Constituição de Pouso Alegre correspondeu:", ("à Lei Orgânica atual", "a um projeto de reforma constitucional do Império impresso na cidade", "à Constituição Federal de 1988", "ao código de posturas municipal"), "b", "Foi um projeto político do Período Regencial, não uma constituição municipal vigente.", "IBGE — Histórico de Pouso Alegre"),
    _hq("v16-hg-14", "Autonomia", "O pelourinho levantado em 1832 simbolizava:", ("a fiscalização de trânsito moderno", "a autonomia e o poder municipal da vila", "a fundação do distrito industrial", "a criação do museu municipal"), "b", "No contexto da época, o pelourinho estava associado à instalação da autoridade municipal.", "IBGE — Histórico de Pouso Alegre"),
    _hq("v16-hg-15", "Território", "São José do Pântano foi criado como distrito e anexado a Pouso Alegre em:", ("1848", "1891", "1953", "1976"), "d", "A Lei Estadual nº 6.769, de 13/05/1976, criou o distrito.", "IBGE — Formação administrativa"),
    _hq("v16-hg-16", "Território", "A história dos limites de Pouso Alegre demonstra que:", ("o território municipal nunca mudou", "distritos podem ser criados, anexados, desmembrados ou emancipados", "bairro e distrito são sempre sinônimos", "todo distrito se torna município automaticamente"), "b", "A formação territorial é dinâmica e resultou de vários atos administrativos.", "IBGE — Formação administrativa"),
    _hq("v16-hg-17", "Hidrografia", "Dois cursos d'água essenciais para compreender a estrutura urbana de Pouso Alegre são:", ("São Francisco e Paraná", "Mandu e Sapucaí-Mirim", "Tietê e Paraíba do Sul", "Doce e Jequitinhonha"), "b", "Mandu e Sapucaí-Mirim atravessam e estruturam o território local.", "Plano de Mobilidade — Leitura técnica"),
    _hq("v16-hg-18", "Hidrografia", "A ocupação intensa de planícies fluviais exige atenção porque essas áreas:", ("não recebem chuva", "podem estar sujeitas a inundações", "são sempre montanhosas", "impedem qualquer tipo de via"), "b", "Planícies próximas a rios podem integrar áreas naturais de inundação.", "Documentos técnicos municipais"),
    _hq("v16-hg-19", "Geografia urbana", "A impermeabilização excessiva do solo urbano tende a:", ("aumentar a infiltração", "reduzir totalmente o escoamento", "aumentar o escoamento superficial", "eliminar a necessidade de drenagem"), "c", "Pavimento e construções reduzem infiltração e aceleram a água na superfície.", "Geografia urbana aplicada"),
    _hq("v16-hg-20", "Planejamento urbano", "O Plano Diretor é melhor definido como:", ("lista de nomes de ruas", "instrumento básico da política de desenvolvimento e expansão urbana", "plano exclusivo de policiamento", "cadastro de bens tombados apenas"), "b", "O Plano Diretor orienta organização territorial, desenvolvimento e expansão urbana.", "Lei Municipal nº 6.476/2021"),
    _hq("v16-hg-21", "Mobilidade", "Mobilidade urbana abrange:", ("somente automóveis particulares", "apenas pavimentação", "deslocamentos de pessoas e cargas por diferentes modos", "exclusivamente viagens intermunicipais"), "c", "Inclui pedestres, acessibilidade, transporte coletivo, bicicletas, veículos e cargas.", "Plano de Mobilidade de Pouso Alegre"),
    _hq("v16-hg-22", "Demografia", "De acordo com o Censo 2022, Pouso Alegre possuía aproximadamente:", ("52 mil habitantes", "102 mil habitantes", "152 mil habitantes", "252 mil habitantes"), "c", "O Censo 2022 registrou 152.212 pessoas.", "IBGE Cidades e Estados"),
    _hq("v16-hg-23", "Indicadores", "Ao comparar o Censo 2022 com a estimativa populacional de 2025, é correto:", ("ignorar o ano porque os valores são permanentes", "distinguir contagem censitária de estimativa e indicar a referência temporal", "somar os dois valores", "considerar estimativa como área territorial"), "b", "Indicadores só fazem sentido com fonte, conceito e ano de referência.", "IBGE Cidades e Estados"),
    _hq("v16-hg-24", "Polo regional", "A condição de polo regional de Pouso Alegre está associada principalmente:", ("ao isolamento de municípios vizinhos", "à concentração de comércio, indústria, saúde, educação, logística e serviços", "à ausência de deslocamentos pendulares", "ao predomínio exclusivo de uma atividade"), "b", "A diversidade de funções atrai pessoas e fluxos de uma área regional.", "Prefeitura — Infraestrutura; IBGE"),
    _hq("v16-hg-25", "Geografia urbana", "Deslocamento pendular é:", ("mudança definitiva de município", "viagem frequente entre residência e trabalho ou estudo", "movimento natural dos rios", "expansão de uma área industrial"), "b", "É o deslocamento recorrente, geralmente diário, sem mudança definitiva de residência.", "Geografia urbana"),
    _hq("v16-hg-26", "Patrimônio", "O tombamento de um bem cultural tem por objetivo principal:", ("apagar sua memória", "reconhecer e proteger seu valor cultural", "transformá-lo automaticamente em propriedade federal", "impedir todo uso público"), "b", "Tombamento é instrumento de proteção, com regras de preservação compatíveis com o valor reconhecido.", "Prefeitura — Turismo e patrimônio"),
    _hq("v16-hg-27", "Patrimônio", "Entre os espaços de memória destacados pela Prefeitura encontra-se:", ("Museu Histórico Municipal Tuany Toledo", "Museu do Amanhã", "Museu Imperial de Petrópolis", "Museu do Ipiranga"), "a", "O Museu Tuany Toledo preserva e comunica a memória histórica municipal.", "Prefeitura — Turismo"),
    _hq("v16-hg-28", "Aplicação GCM", "Conhecer território e patrimônio ajuda a GCM porque:", ("autoriza investigação criminal sem limite", "melhora prevenção e proteção de bens, serviços, espaços e eventos dentro das competências legais", "substitui o Plano Diretor", "elimina a necessidade de integração institucional"), "b", "Conhecimento local melhora diagnóstico e prevenção, mas não cria competências fora da lei.", "História local aplicada à atuação municipal"),
]

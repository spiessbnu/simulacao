// FALAS DE EXEMPLO, escritas para testar a interface.
// Não foram geradas pelos agentes e não são dados da pesquisa.
//
// Cada personagem tem falas por pauta, na ordem de PAUTAS (0 a 3), e falas
// "gerais", que servem a qualquer pauta e entram quando as primeiras acabam.
const FALAS_EXEMPLO = {
  luciana: {
    pautas: [
      [
        "Comecemos por uma distinção. Acolher quem foge da guerra é um dever moral; abrir mão de regras de entrada é outra coisa. Uma nação é também uma comunidade de confiança, e a confiança depende de leis que valem para todos. A pergunta que deixo é: como ser generoso sem tornar a lei irrelevante para quem a cumpriu?",
        "Percebo que a palavra “deportação” assusta, e com razão, quando pensamos em famílias. Mas a alternativa não pode ser fingir que a fronteira não existe. Prefiro critérios claros, processos rápidos e decisões individuais. A lei previsível protege, inclusive, o imigrante, que deixa de depender do favor de alguém.",
        "Vejam que ninguém aqui defendeu crueldade. O desacordo é sobre meios. Uma política prudente separa quem trabalha e se integra de quem comete crimes, e trata os casos de modo diferente. Prudência, na tradição conservadora, não é frieza: é medir as consequências antes de agir.",
      ],
      [
        "Tocqueville observou que a liberdade política se aprende pela prática, nas associações e na vida local. A pergunta é se uma prática imposta ensina alguma coisa. Tendo a pensar que o voto livre vale mais, porque expressa uma escolha. Mas reconheço o risco: quem se ausenta deixa que outros decidam por ele.",
        "Há uma diferença entre dever moral e obrigação legal. Eu acredito que todos devem votar; não estou certa de que o Estado deva punir quem não vota. Quando a lei toma o lugar da responsabilidade, a responsabilidade enfraquece. O que nos faria votar mesmo sem multa?",
        "O argumento da representatividade merece respeito. Se apenas os mais ricos comparecem, o resultado se distorce. Mas a solução pode estar em partidos melhores, escolas melhores e informação de qualidade, e não na obrigação em si.",
      ],
      [
        "O mérito é um princípio valioso: queremos que o esforço seja reconhecido. A dificuldade é que ele supõe um ponto de partida razoavelmente justo. Por isso prefiro critérios sociais, ligados à renda e à escola pública, e um investimento sério na educação básica. Onde vocês colocariam a linha entre corrigir e dividir?",
        "Reconheço que a história pesa. Mas uma política deve ser julgada também pelo que produz a longo prazo. Se a cota se torna permanente, talvez seja sinal de que a escola continua falhando. Uma boa política de cotas deveria trabalhar para se tornar desnecessária.",
        "Gosto que o debate tenha chegado à escola básica. É ali que a liberdade começa: quem lê bem e raciocina bem escolhe melhor. As universidades recebem o resultado de doze anos de acertos e erros anteriores.",
      ],
      [
        "Schumpeter chamou de destruição criadora o movimento em que o novo substitui o antigo. É um processo doloroso, mas dele vieram ganhos reais de bem-estar. A questão é como atravessá-lo sem destruir ofícios, famílias e comunidades que dão sentido à vida das pessoas.",
        "Não acredito que a tecnologia tenha vontade própria. Ela amplia escolhas humanas, boas e ruins. Por isso o caráter e a educação importam tanto quanto a inovação. Uma sociedade livre precisa de pessoas capazes de usar a ferramenta sem se tornarem instrumento dela.",
        "Concordo que os ganhos nem sempre chegam a todos. Mas frear a inovação costuma prejudicar justamente quem mais precisa dela. Prefiro facilitar a requalificação e o pequeno negócio a tentar congelar o mercado de trabalho.",
      ],
    ],
    gerais: [
      "Vamos ouvir com calma. Discordar bem é uma forma de respeito: significa levar o argumento do outro a sério. Alguém consegue resumir a posição contrária à sua de um modo que o colega aceite como justo?",
      "Burke descrevia a sociedade como uma parceria entre os vivos, os mortos e os que ainda vão nascer. Pensem nisso ao propor uma mudança: o que herdamos que vale preservar, e o que devemos a quem vem depois?",
      "Boas intenções não bastam para uma boa política. Precisamos perguntar quem executa, quem paga e o que acontece se der errado. Quais seriam os efeitos não desejados da solução que vocês defendem?",
      "Noto que estamos mais próximos do que parecia no início. Restam diferenças importantes, e isso é saudável. Uma instituição sólida é aquela que permite que elas convivam sem que ninguém precise ser silenciado.",
    ],
  },
  luigi: {
    pautas: [
      [
        "Hannah Arendt falava do “direito a ter direitos”: quem perde o vínculo com um Estado perde, na prática, quase toda proteção. É por aí que eu começaria. Antes de perguntar quanto custa o imigrante, cabe perguntar por que uma pessoa em situação irregular fica tão vulnerável à exploração.",
        "Reparem na contradição: a economia usa o trabalho dessas pessoas e, ao mesmo tempo, nega a elas o reconhecimento. A irregularidade não elimina o trabalhador, apenas o torna mais barato e silencioso. Regularizar é também proteger os salários de todos.",
        "O medo de perder emprego ou serviço público é real e não deve ser ridicularizado. Mas ele costuma mirar o alvo errado. A falta de vagas no posto de saúde vem de decisões de orçamento, tomadas bem longe da fronteira.",
      ],
      [
        "T. H. Marshall pensou a cidadania como um conjunto de direitos civis, políticos e sociais. O voto obrigatório conecta essas camadas: obriga o candidato a falar também com a periferia. Se só vota quem tem tempo, transporte e folga, a democracia passa a ouvir sempre os mesmos.",
        "Compreendo o argumento da liberdade individual. Mas a escolha de não votar não é igualmente livre para todos. Para uns é protesto; para outros é falta de dinheiro para o ônibus. Tratar as duas situações como iguais esconde a desigualdade.",
        "Votar não esgota a democracia. Conselhos, sindicatos, grêmios e movimentos também formam cidadãos. Defendo a obrigatoriedade como um piso, não como teto. O que esta escola poderia decidir coletivamente e ainda não decide?",
      ],
      [
        "Bourdieu mostrou que a escola pode transformar privilégio herdado em mérito aparente. Quem cresce com livros, viagens e tempo para estudar chega à prova em vantagem, e a prova chama isso de talento. As cotas não negam o esforço; reconhecem que as condições do esforço são desiguais.",
        "Renda e raça se cruzam, mas não são a mesma coisa. Uma pessoa negra pode sofrer discriminação mesmo quando a renda sobe. Por isso uma política apenas social deixa uma parte do problema de fora. O ideal é combinar os critérios e avaliar os resultados.",
        "Melhorar a escola básica é indispensável, e ninguém sério discorda disso. O problema é usar essa meta para adiar a outra. Quem tem dezoito anos hoje não pode esperar uma reforma que leva uma geração inteira.",
      ],
      [
        "Marx observava que a máquina poderia reduzir o trabalho de todos, mas, sob certas relações sociais, intensifica o trabalho de alguns e descarta outros. A pergunta decisiva não é se a tecnologia é boa, e sim quem decide sobre ela e quem fica com o ganho.",
        "Pensem no entregador por aplicativo. A tecnologia aparece como liberdade: você escolhe o horário. Mas quem define o preço, a rota e o bloqueio é um sistema que ele não conhece. É uma nova forma de comando, sem um chefe visível.",
        "Isso não significa rejeitar a inovação. Trabalhadores também usam redes para se organizar, trocar informação e negociar. A tecnologia é um terreno em disputa, e disputas dependem de regra, organização e conhecimento.",
      ],
    ],
    gerais: [
      "Observem como a nossa posição social influencia o que nos parece óbvio. Isso não invalida a opinião de ninguém, mas pede cuidado. O que cada um de vocês vê, do lugar onde está, que o colega talvez não veja?",
      "Há uma tensão interessante entre as falas de vocês: uns partem do indivíduo, outros das condições em que ele vive. As ciências sociais convivem com essa pergunta há muito tempo. É possível explicar uma escolha sem olhar para as opções disponíveis?",
      "Cuidado com a ideia de que as coisas sempre foram assim. O que hoje parece natural foi construído por pessoas, em conflito, em certo momento. Se foi construído, pode ser discutido. Quem ganhou e quem perdeu com esse arranjo?",
      "Sigo convencido de que a igualdade de condições é o ponto central. Mas o debate avançou, porque apareceram exemplos concretos. Tentem agora ligar o caso que vocês contaram a uma causa mais geral.",
    ],
  },
  sofia: {
    pautas: [
      [
        "Gente, imagina largar tudo e recomeçar do zero em outro país? Isso é coragem nível máximo! Quem tem essa garra merece uma chance de mostrar resultado. Foco e atitude abrem qualquer porta!",
        "A mãe de uma amiga chegou aqui sem falar português e hoje tem uma confeitaria. Problema? Ela viu degrau! Dá oportunidade e a pessoa voa.",
        "Em vez de mandar embora, que tal mentoria? Curso, idioma, primeiro emprego. Quem tem meta, constrói. Bora pensar em solução, pessoal!",
      ],
      [
        "Votar é tipo treino: ninguém quer ir, mas depois você agradece! Se não tem meta, vira estatística, e se não vota, vira plateia. Bora ser protagonista!",
        "Eu acho que ninguém precisaria obrigar se cada um tivesse propósito. Meu primo não ligava pra nada, aí foi mesário e mudou a cabeça. Atitude, galera!",
        "Quer mudar o país? Começa pelo seu título de eleitor! Pequenos passos, grandes resultados. Anota essa.",
      ],
      [
        "Eu acredito que todo mundo tem um potencial gigante! A cota abre a porta, mas quem atravessa é você. É oportunidade mais atitude, a conta fecha!",
        "Uma menina do meu cursinho entrou por cota e hoje é a melhor da turma. Ela pegou a chance e acelerou. História assim me arrepia!",
        "Bora parar de olhar pra vaga do outro e focar no próprio processo? Comparação trava. Disciplina destrava!",
      ],
      [
        "Tecnologia é oportunidade batendo na porta! Meu primo aprendeu a editar vídeo pelo celular e já tem cliente. Quem se adapta, cresce. Acorda pra vida, pivete!",
        "O robô vai pegar seu emprego? Então aprende a mandar no robô! Curso gratuito tem de monte. O que falta é foco.",
        "Tá, eu sei que nem todo mundo tem internet boa. Mas começa com o que tem! Feito é melhor que perfeito.",
      ],
    ],
    gerais: [
      "Adorei esse ponto! Mas bora virar a chave: menos reclamação, mais plano de ação. O que cada um aqui pode fazer essa semana?",
      "Gente, energia lá em cima! Todo desafio é um convite pra crescer. Se fosse fácil, todo mundo fazia.",
      "Olha, eu respeito quem pensa diferente. Opinião contrária também é treino! Tira a gente da zona de conforto.",
      "Resumindo: propósito, foco e constância. Serve pra prova, serve pro país. Quem topa esse compromisso?",
    ],
  },
  juliana: {
    pautas: [
      [
        "Ah, eu acho que os dois lados têm razão, né? Tem que ter regra, mas também tem que ajudar as pessoas. Sei lá, depende muito do caso.",
        "É, pensando bem, faz sentido o que falaram. Eu tinha pensado outra coisa, mas agora concordo também. É complicado mesmo.",
        "Acho que ninguém queria estar nessa situação, né? Mas também entendo quem se preocupa. Não sei bem o que eu faria.",
      ],
      [
        "Eu acho bom ser obrigatório, porque todo mundo participa. Mas se fosse facultativo também seria legal, porque aí cada um escolhe. Os dois funcionam, eu acho.",
        "Verdade, isso que você disse faz sentido. E o que falaram antes também. Talvez dê pra juntar um pouco das duas coisas?",
        "Eu ainda não votei, então nem sei se posso falar muito. Mas concordo com a maioria.",
      ],
      [
        "Acho as cotas importantes, sim. Mas entendo quem acha injusto, porque estudou bastante também. Os dois lados têm um pouco de razão, né?",
        "Ah, então, se é assim, eu concordo. Eu só não queria que ninguém ficasse chateado com isso.",
        "Pode ser que melhorar a escola resolva. Ou as cotas. Ou os dois juntos, talvez? Qualquer um tá bom.",
      ],
      [
        "Eu gosto de tecnologia, ajuda bastante. Mas também atrapalha um pouco, né? Acho que depende de como a pessoa usa.",
        "É, tem gente que perde o emprego, e isso é ruim. Mas tem gente que ganha, e isso é bom. Fica meio equilibrado, acho.",
        "Concordo com o que falaram do celular. E com o contrário também, na verdade. Tudo tem dois lados.",
      ],
    ],
    gerais: [
      "Hum, pode ser. Eu não tinha pensado por esse lado, mas acho que você tem razão.",
      "Eu tô de acordo com todo mundo, na verdade. Acho que a gente tá falando quase a mesma coisa.",
      "Não quero discutir, tá? Se vocês acham isso, por mim tudo bem.",
      "Ai, difícil escolher. Acho que vou ficar no meio-termo mesmo.",
    ],
  },
  mateus: {
    pautas: [
      [
        "Na minha igreja tem um grupo que recebe famílias de fora com roupa, comida e ajuda nos documentos. Quando você senta pra almoçar com a pessoa, ela deixa de ser “ilegal” e vira o seu Pedro, a dona Ana. Eu entendo que precisa ter lei, mas acho que ela tem que enxergar gente.",
        "O que mais me preocupa é separar pais e filhos. Família é a base de tudo. Se a pessoa trabalha direito e cuida dos seus, eu acho mais justo ajudar a regularizar do que mandar embora.",
        "Também acho que ajudar não é só papel do governo. Se cada comunidade acolhesse uma família, já mudava muita coisa. Sei que tem igreja que fala bonito e não faz, e isso me incomoda.",
      ],
      [
        "Meu avô se arruma pra ir votar como se fosse dia de festa. Ele diz que é um cuidado com os outros, não só com ele. Eu vejo assim: a gente vota pensando em quem mais precisa. Se precisa obrigar, tudo bem, mas o bonito é ir por consciência.",
        "Uma coisa que eu não gosto é quando alguém usa a fé pra mandar no voto dos outros. A igreja pode conversar sobre valores, mas na hora da urna é a consciência de cada um. Nisso eu acho que a gente já errou.",
        "Eu respeito quem não quer votar. Mas eu perguntaria: quem vai falar por quem está doente, sozinho ou sem força? Participar também é uma forma de caridade.",
      ],
      [
        "Eu penso numa mesa de família: se um filho passou fome, você serve ele primeiro. Não é porque gosta menos dos outros. Pra mim, a cota tem um pouco disso. Só acho que não pode virar motivo pra um olhar torto pro outro.",
        "Lá na paróquia tem um cursinho voluntário, e dá pra ver quanta gente capaz só não teve chance. Tem menino que estuda depois do trabalho. Ajudar esse menino não tira a dignidade de ninguém.",
        "Entendo quem se sente injustiçado, porque também estudou muito. A gente precisa ouvir essa pessoa sem chamar de egoísta. Mas acho que dá pra reconhecer o esforço dela e corrigir uma injustiça antiga ao mesmo tempo.",
      ],
      [
        "Durante um tempo meu avô só conseguia ver a família por chamada de vídeo, e isso foi uma bênção. Mas também vejo almoço de domingo com todo mundo no celular. A tecnologia aproxima quem está longe e às vezes afasta quem está perto.",
        "O trabalho dá dignidade. Quando uma máquina entra e a pessoa sai, não se perde só o salário, se perde o lugar dela. A empresa que ganha com isso devia ter responsabilidade com quem ficou pra trás.",
        "Não acho que seja pecado querer progresso. O erro é tratar gente como peça. Se a tecnologia sobra pra poucos e falta pra muitos, a gente precisa repartir melhor.",
      ],
    ],
    gerais: [
      "Eu tento me colocar no lugar do outro antes de responder. Nem sempre consigo, mas ajuda. Acho que a gente está falando de pessoas, e não só de ideias.",
      "Concordo em parte. Só queria lembrar que dá pra ser firme no que acredita sem machucar quem pensa diferente. Foi isso que aprendi em casa.",
      "Tenho um tio que passou por uma dificuldade grande e foram os vizinhos que seguraram a barra. Por isso acredito que solução boa começa perto da gente.",
      "Não tenho resposta pronta. Mas, na dúvida, prefiro o caminho que cuida de quem tem menos.",
    ],
  },
  vinicius: {
    pautas: [
      [
        "Todo mundo fala em deportar até precisar de alguém pra carregar caixa. Trabalho com dois caras de fora no depósito. Chegam antes de mim e ganham menos. Mas o problema são eles, claro.",
        "Muda a lei, muda o governo, e o cara continua sem documento, trabalhando do mesmo jeito. Boa sorte tentando mudar isso aí.",
        "Eu reclamo do meu trampo, mas pelo menos tenho teto e RG. Tem gente que não tem nem isso pra reclamar.",
      ],
      [
        "Obrigatório ou não, segunda-feira eu trabalho igual. Eu voto porque a multa existe e a fila é curta. Não esperem discurso.",
        "Se fosse facultativo, metade do meu bairro ia dormir. E político nenhum ia sentir falta. Tirem suas conclusões.",
        "Já vi candidato prometer asfalto três eleições seguidas. A rua continua de terra. Mas a foto ficou boa.",
      ],
      [
        "Vou usar a cota de escola pública, sim. Saio do trabalho às seis e estudo até dormir em cima do caderno. Se isso é privilégio, tá mal distribuído.",
        "Falam em consertar a escola básica desde que eu tava nela. Vou me formar e o ventilador ainda não gira.",
        "Entrar na faculdade é uma parte. Depois tem ônibus, almoço, aluguel. Sobre isso ninguém faz debate.",
      ],
      [
        "Colocaram caixa automático no mercado. Disseram que ia sobrar tempo pra gente. Sobrou mesmo: mandaram dois embora.",
        "Tecnologia ajuda, não vou mentir. Estudo por vídeo no ônibus. Só não me venham dizer que o aplicativo é meu amigo.",
        "Todo ano tem uma profissão do futuro nova. Até terminar o curso, já virou profissão do passado.",
      ],
    ],
    gerais: [
      "Bonito na teoria. Na prática, alguém vai pagar a conta, e eu já tenho um palpite de quem.",
      "Não é pessimismo, é experiência. Mas podem continuar, tá interessante.",
      "Até concordo. Só não vou criar expectativa, porque expectativa não paga boleto.",
      "Se funcionar, ótimo, eu admito que errei. Enquanto isso, entro no trabalho às duas.",
    ],
  },
  mariana: {
    pautas: [
      [
        "Tipo, eu tenho pena, real. Mas regra é regra, né? Se eu preciso de visto pra viajar, por que outra pessoa não precisaria? Parece injusto com quem fez tudo certo.",
        "Tá, mas ninguém respondeu: como o país escolhe quem fica? Sem critério vira bagunça. Quem comete crime tem que sair, isso é o básico.",
        "Ok, admito que mandar todo mundo embora nem faz sentido. Mas liberar geral também não, gente. Tem que ter um meio-termo com lei.",
      ],
      [
        "Gente, obrigar a votar é meio contraditório, não? É direito ou é dever? Se a pessoa nem sabe em quem votar, melhor ela ficar em casa, sério.",
        "Meu pai diz que liberdade vem com responsabilidade. Eu votaria mesmo sem ser obrigada. Quem não quer, que assuma a escolha.",
        "Tá, o argumento de quem não tem dinheiro pro ônibus me pegou. Mas aí resolve o ônibus, não obriga o país inteiro.",
      ],
      [
        "Eu acho que quem tira a nota devia entrar, ponto. Mas, tá, eu sei que fiz cursinho caro e isso conta. Então cota por renda eu até entendo.",
        "O que me incomoda é dividir as pessoas por raça. Não era pra todo mundo ser tratado igual? Juro que não é maldade, é dúvida mesmo.",
        "Se a escola pública fosse boa, ninguém tava brigando por vaga. Cobrem isso do governo também, né?",
      ],
      [
        "Gente, sem tecnologia ninguém aqui vivia, sejamos honestos. Empresa que inova cresce e contrata. É assim que funciona, não é maldade.",
        "Falar mal de celular postando do celular é muito bom, né? Mas concordo que tem coisa que passou do limite, tipo criança em rede social.",
        "Ué, mas toda época teve profissão que sumiu. Ninguém chora pelo acendedor de lampião. O pessoal se vira e aprende outra coisa.",
      ],
    ],
    gerais: [
      "Pera, deixa eu rebater. Você tá olhando só um lado. E a responsabilidade de cada um, não conta?",
      "Olha, não concordo, mas o argumento foi bom. Vou ter que pensar numa resposta melhor.",
      "Posso falar? Pra mim, o governo já se mete em coisa demais. Nem tudo se resolve com lei nova.",
      "Tá, nessa parte a gente concorda, que milagre. Mas no resto eu mantenho o que disse, viu?",
    ],
  },
  lucas: {
    pautas: [
      [
        "Acho que todo mundo concorda que ninguém larga a própria casa à toa. O que me pega é a palavra “ilegal”, como se a pessoa fosse o crime. Meus bisavós vieram de fora também, e ninguém chama isso de invasão na festa da cidade. Por que com uns é tradição e com outros é problema?",
        "Entendo a preocupação com posto de saúde lotado, porque eu também espero na fila. Só que a fila já existia antes. Se a pessoa trabalha, compra no mercado e paga imposto no que consome, ela também sustenta o serviço. A gente podia cobrar mais posto, e não menos gente.",
        "Concordo que tem que ter regra. A questão é que tipo de regra. Uma que leva anos pra responder joga a pessoa na mão de quem explora. Regularizar rápido também é organizar.",
      ],
      [
        "Tem uma coisa boa nas duas ideias: todo mundo aqui quer que o voto valha. Mas eu penso na minha rua. Se não fosse obrigatório, patrão nenhum ia facilitar a folga. A obrigação acaba protegendo quem tem menos força pra negociar.",
        "Muita gente lutou pra poder votar: mulheres, trabalhadores, gente que não sabia ler. Não faz tanto tempo assim. Quando escuto “tanto faz”, eu lembro disso. Desistir do voto é mais fácil pra quem já é ouvido de outro jeito.",
        "Dá pra respeitar quem não se identifica com ninguém: existe voto em branco e nulo. A pessoa vai lá e diz “nenhum desses”. Isso é bem diferente de sumir da conta.",
      ],
      [
        "Eu concordo que a escola básica precisa melhorar, e muito. Mas olha a nossa sala e olha a foto de formatura de medicina de uns anos atrás. A diferença não é falta de esforço. Alguma coisa aconteceu antes da prova, e a cota tenta mexer nisso.",
        "Tratar todo mundo igual parece justo, até você lembrar que nem todo mundo saiu do mesmo lugar. É como corrida com largada diferente: não adianta só elogiar quem chegou primeiro. Dá pra reconhecer o esforço dele e arrumar a largada.",
        "Uma coisa que muda quando mais gente entra é a pergunta que se faz lá dentro. Quem veio da periferia pesquisa coisa que ninguém tinha pensado em pesquisar. Todo mundo ganha com isso, não só quem entrou.",
      ],
      [
        "Eu uso tecnologia o dia todo e gosto, não vou ser hipócrita. Mas quem pede comida pelo aplicativo no sofá e quem pedala na chuva vivem duas tecnologias diferentes. Acho que o debate começa aí, em quem fica com a parte boa.",
        "Concordo que sempre teve profissão que acabou. A diferença é o que acontece com a pessoa depois. Se a empresa economiza com a máquina, uma parte disso podia pagar o curso de quem perdeu a vaga. Senão a conta fica só de um lado.",
        "E tem o lado bom: a galera do bairro organizou por mensagem uma vaquinha e um mutirão em dois dias. A ferramenta é a mesma. O que muda é quem está usando e pra quê.",
      ],
    ],
    gerais: [
      "Acho que a gente concorda no objetivo e discorda no caminho. Só queria perguntar: quem fica de fora nessa solução? Quase sempre é a mesma turma, e isso não é coincidência.",
      "Faz sentido, mas eu olharia de onde isso vem. Tem coisa que parece escolha da pessoa e, quando você conhece a história, vê que ela só tinha uma opção.",
      "Gostei do exemplo, porque tira a conversa da teoria. Agora, um caso que deu certo não apaga os muitos que não deram. Os dois precisam entrar na conta.",
      "Não quero vencer o debate, quero entender. Mas com injustiça eu não consigo ficar neutro. Se a gente vê e não fala nada, já escolheu um lado.",
    ],
  },
  carlos: {
    pautas: [
      [
        "Lá no bairro tem um haitiano que é pedreiro dos bons. Levantou metade das casas da rua. Aí o cara é “problema” no jornal e “meu amigo” na hora do orçamento, né?",
        "Engraçado, me param pra pedir documento e eu nasci aqui. Imagina o que passa quem tem sotaque. Fala pra mim que é só questão de papel.",
        "Dizem que eles tiram emprego. Que emprego? O que sobra é o que ninguém quer. Minha tia faz faxina com três de fora, ninguém disputou a vaga.",
      ],
      [
        "Eleição é a única época em que político acha o meu bairro no mapa. Se o voto não for obrigatório, aí nem de dois em dois anos.",
        "Minha avó vai votar de bengala, e a gente aqui achando cansativo apertar botão. Tá bom, então.",
        "Vota quem quer? Beleza. Mas quem faz a lei quer que você não queira. Pensa nisso aí.",
      ],
      [
        "Minha escola ficou meses sem professor de física. Aí na prova cai física. Mas é tudo mérito, relaxa.",
        "Já entrei em loja e o segurança virou minha sombra. Então não me fala que cor não faz diferença, porque eu tava lá.",
        "Meu primo entrou por cota e a família toda foi na matrícula. Primeiro da casa na faculdade. Isso ninguém coloca na conta.",
      ],
      [
        "Meu irmão entrega de moto. O aplicativo chama ele de parceiro. Quando a moto quebrou, o parceiro sumiu.",
        "Aula online foi linda. Três irmãos, um celular, e o sinal só pegava na laje. Futuro demais.",
        "Mas ó, foi vídeo na internet que ensinou meu vizinho a consertar geladeira. Hoje vive disso. Então tem os dois lados.",
      ],
    ],
    gerais: [
      "Falar é fácil. Passa uma semana lá no bairro e depois a gente continua essa conversa.",
      "Olha, até que você mandou bem nessa. Só faltou combinar com quem pega três ônibus por dia.",
      "Minha mãe resolve problema maior que esse antes das seis da manhã, e ninguém chama ela pra debate.",
      "Tá certo, todo mundo tem opinião. Eu tenho opinião e boleto.",
    ],
  },
};

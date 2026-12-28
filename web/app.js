{
  const $ = (id) => document.getElementById(id);
  const novo = (tag, props = {}, ...filhos) => {
    const e = Object.assign(document.createElement(tag), props);
    e.append(...filhos);
    return e;
  };
  const foto = (nome) => `assets/${nome}.png`;
  const pose = (nome, falando) => `assets/${nome}-${falando ? "falando" : "ouvindo"}.png`;
  const professores = Object.keys(PERSONAGENS).filter((n) => PERSONAGENS[n].papel === "professor");
  const estudantes = Object.keys(PERSONAGENS).filter((n) => PERSONAGENS[n].papel === "estudante");
  const MODELOS = ["gpt-6-luna", "gpt-4o-mini"];
  const antigoDesligado = new Date() >= new Date(2027, 0, 15);

  // ---------- Preferências (só neste navegador) ----------
  const CHAVE = "sala-simulada:v1";
  const config = {
    pauta: 0, professor: "luciana", estudantes: ["carlos", "lucas", "mariana", "mateus"], rodadas: 5, modelo: MODELOS[0],
    velocidade: 1, digitacao: !matchMedia("(prefers-reduced-motion: reduce)").matches, grande: false,
  };
  try {
    const s = JSON.parse(localStorage.getItem(CHAVE)) || {};
    if (PAUTAS[s.pauta]) config.pauta = s.pauta;
    if (professores.includes(s.professor)) config.professor = s.professor;
    if (Array.isArray(s.estudantes) && s.estudantes.length <= 4 && s.estudantes.every((n) => estudantes.includes(n))) config.estudantes = [...new Set(s.estudantes)];
    if (s.rodadas >= 5 && s.rodadas <= 10) config.rodadas = Math.round(s.rodadas);
    if (MODELOS.includes(s.modelo)) config.modelo = s.modelo;
    if ([0.5, 1, 1.5, 2].includes(s.velocidade)) config.velocidade = s.velocidade;
    for (const k of ["digitacao", "grande"]) if (typeof s[k] === "boolean") config[k] = s[k];
  } catch { /* sem armazenamento, valem os padrões */ }
  if (antigoDesligado) config.modelo = MODELOS[0];
  const guardar = () => { try { localStorage.setItem(CHAVE, JSON.stringify(config)); } catch { /* idem */ } };

  const mostrar = (tela) => {
    for (const t of ["preparar", "debate", "fim"]) $(t).hidden = t !== tela;
    scrollTo(0, 0);
  };

  // ---------- Tela de preparação ----------
  let criando = false; // enquanto o servidor confere a chave

  // A chave vive só no campo da página. Nunca vai para `config`, que é gravado
  // no navegador, nem para os arquivos exportados.
  const lerChave = () => $("campo-openai").value.trim();
  $("ver-chave").onclick = () => {
    const oculta = $("campo-openai").classList.toggle("oculta");
    $("ver-chave").textContent = oculta ? "Mostrar" : "Ocultar";
    $("ver-chave").setAttribute("aria-pressed", oculta);
  };
  $("campo-openai").oninput = () => { $("erro-iniciar").textContent = ""; };
  $("campo-openai").onkeydown = (e) => { if (e.key === "Enter" && !$("iniciar").disabled) iniciar(); };

  const cartao = (nome) => {
    const p = PERSONAGENS[nome];
    const escolher = novo("button", { type: "button", className: "escolher" }, novo("img", { src: foto(nome), alt: "", width: 256, height: 256 }), p.nome, novo("span", { textContent: p.curto }));
    escolher.dataset.nome = nome;
    escolher.style.height = "auto";
    escolher.onclick = () => escolherPersonagem(nome);
    const ver = novo("button", { type: "button", className: "ver", textContent: "Ver persona" });
    ver.setAttribute("aria-label", `Ver persona de ${p.nome}`);
    ver.onclick = () => abrirPersona(nome);
    return novo("div", { className: "cartao" }, escolher, ver);
  };

  const escolherPersonagem = (nome) => {
    const { papel, nome: rotulo } = PERSONAGENS[nome];
    let recado = "";
    if (papel === "professor") config.professor = nome;
    else if (config.estudantes.includes(nome)) config.estudantes = config.estudantes.filter((n) => n !== nome);
    else if (config.estudantes.length < 4) config.estudantes.push(nome);
    else recado = `A turma já tem quatro estudantes. Retire alguém para incluir ${rotulo}.`;
    pintarPreparo(recado);
  };

  const abrirPersona = (nome) => {
    const p = PERSONAGENS[nome];
    $("p-foto").src = foto(nome);
    $("p-nome").textContent = p.nome;
    $("p-curto").textContent = p.curto;
    $("p-iniciativa").textContent = `Iniciativa ${p.iniciativa} de 5`;
    $("p-texto").textContent = p.persona;
    $("d-persona").showModal();
  };

  const pintarPreparo = (recado = "") => {
    guardar();
    const faltam = 4 - config.estudantes.length;
    for (const b of document.querySelectorAll(".escolher"))
      b.setAttribute("aria-pressed", b.dataset.nome === config.professor || config.estudantes.includes(b.dataset.nome));
    $("contagem-turma").textContent = recado || (faltam ? `Escolha mais ${faltam} ${faltam === 1 ? "estudante" : "estudantes"}.` : "Turma completa.");
    $("texto-pauta").textContent = PAUTAS[config.pauta].texto;
    $("rodadas").textContent = config.rodadas;
    $("menos").disabled = config.rodadas <= 5;
    $("mais").disabled = config.rodadas >= 10;
    $("nota-rodadas").textContent = `${config.rodadas * 5} falas depois da abertura.`;
    $("iniciar").disabled = faltam > 0 || criando;
    $("iniciar").textContent = criando ? "Conferindo…" : "Iniciar debate";
    $("erro-iniciar").textContent = "";
    $("resumo").textContent = [config.professor, ...config.estudantes].map((n) => PERSONAGENS[n].nome).join(", ") + `. ${PAUTAS[config.pauta].titulo}, ${config.rodadas} rodadas.`;
  };

  $("professores").append(...professores.map(cartao));
  $("estudantes").append(...estudantes.map(cartao));
  $("pautas").append(...PAUTAS.map((p, i) => {
    const r = novo("input", { type: "radio", name: "pauta", id: `pauta-${i}`, checked: i === config.pauta });
    r.onchange = () => { config.pauta = i; pintarPreparo(); };
    return novo("label", { className: "opcao" }, r, novo("span", { textContent: p.titulo }));
  }));
  $("menos").onclick = () => { config.rodadas--; pintarPreparo(); };
  $("mais").onclick = () => { config.rodadas++; pintarPreparo(); };
  for (const r of document.querySelectorAll("[name=modelo]")) {
    r.checked = r.value === config.modelo;
    r.onchange = () => { config.modelo = r.value; pintarPreparo(); };
  }
  if (antigoDesligado) {
    $("m-antigo").disabled = true;
    $("nota-antigo").textContent = "gpt-4o-mini, desligado pela OpenAI em 14/1/2027";
  }

  // ---------- Debate ----------
  // `falas` guarda o que já foi exibido; `vista` é a fala na tela. Voltar muda
  // só `vista`: o controle é da exibição, não do que os agentes dizem.
  let d = null;
  let relogio = 0;
  const parar = () => { clearTimeout(relogio); relogio = 0; };

  const iniciar = async () => {
    if (criando) return;
    const chave = lerChave();
    const pauta = PAUTAS[config.pauta];
    const turma = [config.professor, ...config.estudantes];
    const { modelo, rodadas } = config;
    let fonte = null;
    let motivo = chave ? "" : "Cole a sua chave da OpenAI para começar.";
    if (chave) {
      criando = true;
      pintarPreparo();
      try { fonte = await FonteServidor.criar({ chave, modelo, pauta: pauta.titulo, turma, rodadas }); }
      catch (e) { motivo = e.message; }
      criando = false;
      pintarPreparo();
    }
    if (!fonte) {
      $("erro-iniciar").textContent = motivo;
      if (!chave) $("campo-openai").focus();
      return;
    }
    d = {
      fonte, turma, pauta: pauta.titulo, modelo, rodadas, total: rodadas * turma.length,
      falas: [{ turno: 0, falante: turma[0], texto: pauta.texto, gerada: false, abertura: true }],
      vista: 0, letras: 0, tocando: false, esperando: false, proxima: null, salvas: 1,
    };
    $("d-pauta").textContent = d.pauta;
    $("d-modelo").textContent = `Modelo: ${d.modelo}`;
    $("lista").replaceChildren();
    montarSala();
    mostrar("debate");
    itemTranscricao(0);
    preparar();
    exibir(0);
    $("avancar").focus();
  };

  const montarSala = () => {
    $("lugares").replaceChildren(...d.turma.map((nome, i) => {
      const lugar = novo("div", { className: `lugar ${i ? "est" : "prof"}` },
        novo("img", { className: "busto", src: pose(nome, false), alt: "", width: 94, height: i ? 114 : 92 }));
      if (i) lugar.style.left = `${[12.5, 37.5, 62.5, 87.5][i - 1]}%`;
      new Image().src = pose(nome, true); // carrega antes, para o gesto não piscar
      const pensa = novo("span", { className: "pensa" }, novo("i", { textContent: "." }), novo("i", { textContent: "." }), novo("i", { textContent: "." }));
      lugar.append(novo("strong", { textContent: PERSONAGENS[nome].nome }), pensa);
      lugar.dataset.nome = nome;
      return lugar;
    }));
  };

  // Pede a fala seguinte enquanto a atual é lida, como no PyGame. Quem fala já
  // foi sorteado no servidor; repetir após um erro mantém a mesma pessoa.
  const preparar = () => {
    if (d.falas.length > d.total) { d.proxima = null; return; }
    d.proxima = { falante: d.fonte.proximo, fala: null, erro: "" };
    const debate = d;
    const pedido = d.proxima;
    debate.fonte.gerar(d.falas.length).then(
      (fala) => { pedido.fala = fala; },
      (e) => { pedido.erro = e.message; debate.tocando = false; },
    ).then(() => {
      if (d !== debate || $("debate").hidden) return;
      if (debate.esperando && pedido.fala) avancar();
      else { if (pedido.erro) debate.esperando = false; pintarDebate(); }
    });
  };

  const naUltima = () => d.vista === d.falas.length - 1;
  const completa = () => d.letras >= d.falas[d.vista].texto.length;

  const exibir = (i, inteira = false) => {
    parar();
    d.vista = i;
    d.letras = inteira || !config.digitacao ? Infinity : 0;
    const f = d.falas[i];
    $("b-nome").textContent = PERSONAGENS[f.falante].nome;
    $("b-tipo").textContent = f.abertura ? "abre o debate com a pauta" : `fala ${i} de ${d.total}`;
    $("b-leitor").textContent = `${PERSONAGENS[f.falante].nome}: ${f.texto}`;
    $("balao").scrollTop = 0;
    pintarTexto();
    pintarDebate();
    agendar();
  };

  // O texto inteiro já ocupa o balão; a parte não digitada fica transparente,
  // para que as linhas não mudem de lugar durante a digitação.
  const pintarTexto = () => {
    const { texto } = d.falas[d.vista];
    $("b-texto").replaceChildren(texto.slice(0, d.letras), novo("span", { textContent: texto.slice(d.letras) }));
  };

  const agendar = () => {
    parar();
    if (!completa()) {
      relogio = setTimeout(() => {
        d.letras += 1;
        pintarTexto();
        if (completa()) pintarDebate();
        agendar();
      }, 24 / config.velocidade);
    } else if (d.tocando) {
      const palavras = d.falas[d.vista].texto.split(/\s+/).length;
      const pausa = config.digitacao ? 1200 + palavras * 60 : 1000 + palavras * 270;
      relogio = setTimeout(avancar, pausa / config.velocidade);
    }
  };

  const avancar = () => {
    if (!completa()) { d.letras = Infinity; pintarTexto(); pintarDebate(); agendar(); return; }
    if (!naUltima()) { exibir(d.vista + 1, true); return; }
    if (d.falas.length > d.total) { encerrar(); return; }
    if (d.proxima.erro) return;
    if (!d.proxima.fala) { parar(); d.esperando = true; pintarDebate(); return; }
    d.esperando = false;
    d.falas.push(d.proxima.fala);
    itemTranscricao(d.falas.length - 1);
    preparar();
    exibir(d.falas.length - 1);
  };

  const irPara = (i) => { d.tocando = false; d.esperando = false; exibir(i, true); };
  const voltar = () => { if (d.vista > 0) irPara(d.vista - 1); };
  const tocar = () => {
    if (d.proxima?.erro && naUltima()) return;
    d.tocando = !d.tocando;
    if (!d.tocando) d.esperando = false;
    // Pausar também interrompe a digitação; retomar continua do mesmo ponto.
    if (d.tocando) agendar(); else parar();
    pintarDebate();
  };

  const itemTranscricao = (i) => {
    const f = d.falas[i];
    const b = novo("button", { type: "button" }, novo("img", { src: foto(f.falante), alt: "", width: 44, height: 44 }),
      novo("b", { textContent: `${PERSONAGENS[f.falante].nome}, ${f.abertura ? "abertura" : `fala ${i}`}` }), novo("span", { textContent: f.texto }));
    b.onclick = () => irPara(i);
    $("lista").append(novo("li", {}, b));
  };

  const pintarDebate = () => {
    const falante = d.falas[d.vista].falante;
    const p = naUltima() ? d.proxima : null;
    for (const l of $("lugares").children) {
      const n = l.dataset.nome;
      l.classList.toggle("fala", n === falante);
      const src = pose(n, n === falante);
      if (l.firstChild.getAttribute("src") !== src) l.firstChild.src = src;
      l.classList.toggle("prepara", !!p && !p.erro && n === p.falante);
      l.classList.toggle("pronta", !!p?.fala);
    }
    $("contador").textContent = d.vista ? `Fala ${d.vista} de ${d.total}` : "Abertura";
    $("progresso").style.width = `${(100 * d.vista) / d.total}%`;
    const fim = naUltima() && d.falas.length > d.total;
    $("voltar").disabled = d.vista === 0;
    $("avancar").disabled = d.esperando || !!(p?.erro && completa());
    $("avancar").textContent = d.esperando ? "Preparando…" : fim && completa() ? "Ver resultado" : "Avançar";
    $("tocar").textContent = d.tocando ? "Pausar" : "Automático";
    $("tocar").setAttribute("aria-pressed", d.tocando);
    $("erro").hidden = !p?.erro;
    if (p?.erro) $("erro-texto").textContent = `${p.erro} O que já foi dito está preservado.`;
    [...$("lista").children].forEach((li, i) => {
      if (i !== d.vista) { li.firstChild.removeAttribute("aria-current"); return; }
      if (li.firstChild.hasAttribute("aria-current")) return;
      li.firstChild.setAttribute("aria-current", "true");
      // Rola só a lista, nunca a página.
      const lista = $("lista");
      const topo = li.offsetTop - lista.offsetTop;
      if (topo < lista.scrollTop) lista.scrollTop = topo;
      else if (topo + li.offsetHeight > lista.scrollTop + lista.clientHeight) lista.scrollTop = topo + li.offsetHeight - lista.clientHeight;
    });
  };

  $("iniciar").onclick = iniciar;
  $("avancar").onclick = () => avancar();
  $("voltar").onclick = voltar;
  $("tocar").onclick = tocar;
  $("repetir").onclick = () => { preparar(); d.esperando = completa(); pintarDebate(); };
  $("encerrar").onclick = () => encerrar();
  $("velocidade").value = config.velocidade;
  $("velocidade").onchange = (e) => { config.velocidade = +e.target.value; guardar(); if (relogio) agendar(); };
  $("abrir-opcoes").onclick = () => { if (d.tocando) tocar(); $("d-opcoes").showModal(); };
  $("digitacao").checked = config.digitacao;
  $("digitacao").onchange = (e) => {
    config.digitacao = e.target.checked;
    guardar();
    if (!config.digitacao && !completa()) { d.letras = Infinity; pintarTexto(); pintarDebate(); agendar(); }
  };
  const aplicarTamanho = () => document.body.classList.toggle("grande", config.grande);
  $("texto-grande").checked = config.grande;
  $("texto-grande").onchange = (e) => { config.grande = e.target.checked; guardar(); aplicarTamanho(); };
  aplicarTamanho();
  for (const b of document.querySelectorAll("[data-fechar]")) b.onclick = () => b.closest("dialog").close();

  addEventListener("keydown", (e) => {
    if ($("debate").hidden || document.querySelector("dialog[open]") || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target.closest?.("select")) return;
    if (e.key === "ArrowRight") { if (!$("avancar").disabled) avancar(); }
    else if (e.key === "ArrowLeft") voltar();
    else if (e.key.toLowerCase() === "p") tocar();
    else if (e.key === " " && !e.target.closest?.("button")) { if (!$("avancar").disabled) avancar(); }
    else return;
    e.preventDefault();
  });

  // ---------- Encerramento ----------
  const contar = (t) => t.split(/\s+/).filter(Boolean).length;

  const encerrar = () => {
    parar();
    d.tocando = d.esperando = false;
    const inteiro = d.falas.length > d.total;
    const linhas = d.turma.map((nome) => {
      const falas = d.falas.filter((f) => f.falante === nome);
      return { nome, falas: falas.length, palavras: falas.reduce((s, f) => s + contar(f.texto), 0) };
    }).sort((a, b) => b.falas - a.falas);
    $("f-titulo").textContent = inteiro ? "Fim do debate" : "Debate interrompido";
    $("f-resumo").textContent = `${d.pauta}. ${d.falas.length - 1} de ${d.total} falas depois da abertura.`;
    $("barras").replaceChildren(...linhas.map((l) => {
      const barra = novo("i");
      barra.style.width = `${(60 * l.falas) / linhas[0].falas}%`;
      return novo("div", { className: "barra-fala" }, novo("img", { src: foto(l.nome), alt: "", width: 56, height: 56 }),
        novo("b", { textContent: PERSONAGENS[l.nome].nome }),
        novo("div", {}, barra, novo("u", { textContent: l.falas }), `${l.palavras} palavras`));
    }));
    $("f-status").textContent = "";
    mostrar("fim");
    $("f-titulo").focus();
  };

  $("rever").onclick = () => { mostrar("debate"); exibir(d.vista, true); };
  // Falas geradas custam dinheiro e só existem nesta página até serem baixadas.
  const semSalvar = () => !!d && d.falas.length > d.salvas;
  const deixarDebate = () => {
    if (semSalvar() && !confirm("Este debate ainda não foi baixado e será perdido. Continuar?")) return false;
    d.fonte.descartar();
    d = null;
    mostrar("preparar");
    return true;
  };
  addEventListener("beforeunload", (e) => { if (semSalvar()) e.preventDefault(); });
  $("repetir-turma").onclick = () => { if (deixarDebate()) iniciar(); };
  $("outra").onclick = deixarDebate;

  // Mesmos campos da coleta de referência (coleta/coletar.py), para que os
  // roteiros de análise leiam os dois. `gerada: false` marca a abertura.
  const CAMPOS = ["turno", "falante", "gerada", "pauta_na_memoria", "modelo_resposta", "system_fingerprint",
    "finish_reason", "tokens_entrada", "tokens_saida", "texto"];
  const exportaveis = () => d.falas.map(({ abertura, ...f }) => f);
  const completo = () => d.falas.length > d.total;
  const exportar = {
    txt: () => [`Debate simulado, com falas geradas por IA (${d.modelo})`, `Pauta: ${d.pauta}`,
      `Turma: ${d.turma.map((n) => PERSONAGENS[n].nome).join(", ")}`,
      `Início: ${new Date(d.fonte.registro.inicio_utc).toLocaleString("pt-BR")}`,
      `Falas geradas: ${d.falas.length - 1} de ${d.total}${completo() ? "" : " (interrompido)"}`, "",
      ...d.falas.map((f) => `[${f.turno}] ${PERSONAGENS[f.falante].nome}: ${f.texto}\n`)].join("\n"),
    // BOM no início, para o Excel reconhecer os acentos.
    csv: () => "\ufeff" + [["debate", "pauta", "semente", "modelo_solicitado", ...CAMPOS],
      ...exportaveis().map((f) => [nomeDebate(), d.pauta, d.fonte.registro.semente, d.modelo, ...CAMPOS.map((c) => f[c] ?? "")])]
      .map((l) => l.map((c) => `"${String(c).replaceAll('"', '""')}"`).join(",")).join("\r\n"),
    json: () => JSON.stringify({ id: nomeDebate(), origem: "versao_web", ...d.fonte.registro, completo: completo(), falas: exportaveis() }, null, 2),
  };
  const nomeDebate = () => `debate_${d.fonte.registro.inicio_utc.slice(0, 19).replace(/[-:]/g, "").replace("T", "_")}`;
  const TIPOS = { txt: "text/plain", csv: "text/csv", json: "application/json" };

  const salvar = (nome, blob) => {
    const a = novo("a", { href: URL.createObjectURL(blob), download: nome });
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 10000);
  };
  for (const b of document.querySelectorAll("[data-formato]")) {
    b.onclick = () => {
      const f = b.dataset.formato;
      const nome = `${nomeDebate()}.${f}`;
      salvar(nome, new Blob([exportar[f]()], { type: `${TIPOS[f]};charset=utf-8` }));
      d.salvas = d.falas.length;
      $("f-status").textContent = `${nome} baixado.`;
    };
  }
  $("copiar").onclick = async () => {
    try { await navigator.clipboard.writeText(exportar.txt()); $("f-status").textContent = "Texto copiado."; }
    catch { $("f-status").textContent = "O navegador não permitiu copiar."; }
  };

  pintarPreparo();
}

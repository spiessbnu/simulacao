// Fonte de falas do protótipo.
//
// A tela só conhece esta interface:
//   fonte.abertura()    -> { falante, texto }
//   fonte.sortear()     -> nome de quem fala a seguir
//   fonte.gerar(nome)   -> Promise<string>; rejeita se a geração falhar
//   fonte.registrar(nome)
// Na versão com FastAPI, outra classe com os mesmos métodos chamará o servidor
// e a tela não precisará mudar.

// Gerador pseudoaleatório com semente (mulberry32). Não reproduz a sequência do
// `random` do Python: serve para repetir uma demonstração, não uma coleta.
function criarSorteio(semente) {
  let a = semente >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

class FonteExemplo {
  constructor({ pauta, turma, semente }) {
    this.pauta = pauta;
    this.turma = turma; // o primeiro nome é o do professor
    this.sorteio = criarSorteio(semente);
    this.turnos = Object.fromEntries(turma.map((n) => [n, 0]));
    this.usadas = Object.fromEntries(turma.map((n) => [n, 0]));
    this.falharProxima = false;
    this.registrar(turma[0]); // a abertura conta como turno do professor
  }

  abertura() {
    return { falante: this.turma[0], texto: PAUTAS[this.pauta].texto };
  }

  registrar(nome) {
    this.turnos[nome] += 1;
    this.ultimo = nome;
  }

  // Mesma regra de DebateSimulator.escolher_proximo_falante, em debate_core.py:
  // peso = iniciativa × (maior número de turnos − turnos do personagem + 1).
  pesos() {
    const maior = Math.max(...Object.values(this.turnos));
    return this.turma
      .filter((n) => n !== this.ultimo)
      .map((n) => [n, Math.max(1, PERSONAGENS[n].iniciativa) * (maior - this.turnos[n] + 1)]);
  }

  sortear() {
    const pesos = this.pesos();
    let alvo = this.sorteio() * pesos.reduce((s, [, p]) => s + p, 0);
    for (const [nome, peso] of pesos) {
      alvo -= peso;
      if (alvo < 0) return nome;
    }
    return pesos[pesos.length - 1][0];
  }

  // Simula a espera pela resposta do modelo.
  gerar(nome) {
    const espera = 1200 + this.sorteio() * 1600;
    return new Promise((resolver, rejeitar) => {
      setTimeout(() => {
        if (this.falharProxima) {
          this.falharProxima = false;
          rejeitar(new Error("falha simulada"));
          return;
        }
        const { pautas, gerais } = FALAS_EXEMPLO[nome];
        const falas = [...pautas[this.pauta], ...gerais];
        const i = this.usadas[nome]++;
        // Esgotadas as falas, repete só as gerais.
        resolver(i < falas.length ? falas[i] : gerais[(i - falas.length) % gerais.length]);
      }, espera);
    });
  }
}

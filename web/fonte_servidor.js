// Fonte das falas: conversa com o servidor em Python (pasta servidor/), que roda
// a lógica de debate_core.py e chama a OpenAI.
//
// A tela só conhece esta interface:
//   FonteServidor.criar(pedido) -> Promise<fonte>; rejeita com a explicação do erro
//   fonte.registro              -> dados do debate para exportação (sem a chave)
//   fonte.proximo               -> nome de quem fala a seguir, ou null no fim
//   fonte.gerar(turno)          -> Promise<fala>; pode ser repetida se falhar
//   fonte.descartar()
async function pedirAoServidor(caminho, opcoes) {
  let r;
  try {
    r = await fetch(caminho, opcoes);
  } catch {
    throw new Error("O servidor não respondeu. Confira se a janela preta do programa continua aberta.");
  }
  if (r.status === 204) return null;
  const corpo = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(typeof corpo.detail === "string" ? corpo.detail : "O servidor teve um erro inesperado.");
  return corpo;
}

class FonteServidor {
  static async criar(pedido) {
    const dados = await pedirAoServidor("/api/debates", {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(pedido),
    });
    return Object.assign(new FonteServidor(), dados); // id, registro, proximo
  }

  async gerar(turno) {
    const { fala, proximo } = await pedirAoServidor(`/api/debates/${this.id}/falas/${turno}`, { method: "POST" });
    this.proximo = proximo;
    return fala;
  }

  descartar() {
    pedirAoServidor(`/api/debates/${this.id}`, { method: "DELETE", keepalive: true }).catch(() => {});
  }
}

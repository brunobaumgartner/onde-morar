import type { Regiao } from "@/lib/types";

type Props = {
  regiao: Regiao | null;
};

export function ResumoRegiao({ regiao }: Props) {
  if (!regiao) {
    return <p className="texto-ajuda">Clique em uma regiao do mapa para ver o resumo.</p>;
  }

  const scores = [
    ["Seguranca", regiao.score_seguranca],
    ["Transporte", regiao.score_transporte],
    ["Preco", regiao.score_preco],
    ["Comercio", regiao.score_comercio],
    ["Saude", regiao.score_saude],
  ] as const;

  return (
    <div className="painel resumo-regiao">
      <h2>{regiao.nome}</h2>
      <p>{regiao.municipio}</p>
      <strong>Score atual {regiao.score_final.toFixed(1)}</strong>
      <dl>
        {scores.map(([rotulo, valor]) => (
          <div key={rotulo}>
            <dt>{rotulo}</dt>
            <dd>{valor.toFixed(1)}</dd>
          </div>
        ))}
      </dl>
    </div>
  );
}

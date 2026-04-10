import type { EstadoFiltros, FiltrosAtivos, PesosScore } from "@/lib/types";

type Props = {
  filtros: EstadoFiltros;
  onChange: (filtros: EstadoFiltros) => void;
  onAplicar: () => void;
  onResetar: () => void;
};

const criterios: Array<{ chave: keyof PesosScore & keyof FiltrosAtivos; rotulo: string }> = [
  { chave: "seguranca", rotulo: "Seguranca" },
  { chave: "transporte", rotulo: "Transporte" },
  { chave: "preco", rotulo: "Preco" },
  { chave: "comercio", rotulo: "Comercio" },
  { chave: "saude", rotulo: "Saude" },
];

export function PainelFiltros({ filtros, onChange, onAplicar, onResetar }: Props) {
  return (
    <div className="painel">
      <h2>Filtros</h2>
      <p>Combine apenas os criterios ativos no score final.</p>

      {criterios.map((criterio) => (
        <div className="linha-filtro" key={criterio.chave}>
          <label className="checkbox-filtro">
            <input
              type="checkbox"
              checked={filtros.filtrosAtivos[criterio.chave]}
              onChange={(event) =>
                onChange({
                  ...filtros,
                  filtrosAtivos: {
                    ...filtros.filtrosAtivos,
                    [criterio.chave]: event.target.checked,
                  },
                })
              }
            />
            <span>{criterio.rotulo}</span>
            <b>{filtros.pesos[criterio.chave].toFixed(1)}</b>
          </label>
          <input
            type="range"
            min="0"
            max="5"
            step="0.5"
            value={filtros.pesos[criterio.chave]}
            disabled={!filtros.filtrosAtivos[criterio.chave]}
            onChange={(event) =>
              onChange({
                ...filtros,
                pesos: {
                  ...filtros.pesos,
                  [criterio.chave]: Number(event.target.value),
                },
              })
            }
          />
        </div>
      ))}

      <div className="acoes-filtros">
        <button className="botao-primario" type="button" onClick={onAplicar}>
          Aplicar filtros
        </button>
        <button className="botao-secundario" type="button" onClick={onResetar}>
          Resetar
        </button>
      </div>
    </div>
  );
}

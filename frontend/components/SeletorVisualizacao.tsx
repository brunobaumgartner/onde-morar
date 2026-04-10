import type { CamadaMapa, EstadoFiltros, Municipio, TipoVisualizacao } from "@/lib/types";

type Props = {
  filtros: EstadoFiltros;
  municipios: Municipio[];
  camadas: CamadaMapa[];
  onChange: (filtros: EstadoFiltros) => void;
};

export function SeletorVisualizacao({ filtros, municipios, camadas, onChange }: Props) {
  return (
    <div className="painel">
      <h2>Analise</h2>
      <label className="campo-formulario">
        Municipio
        <select
          value={filtros.municipio}
          onChange={(event) => onChange({ ...filtros, municipio: event.target.value })}
        >
          <option value="">Todos os municipios</option>
          {municipios.map((municipio) => (
            <option key={municipio.nome} value={municipio.nome}>
              {municipio.nome}
            </option>
          ))}
        </select>
      </label>

      <label className="campo-formulario">
        Visualizacao
        <select
          value={filtros.tipoVisualizacao}
          onChange={(event) =>
            onChange({ ...filtros, tipoVisualizacao: event.target.value as TipoVisualizacao })
          }
        >
          {camadas.map((camada) => (
            <option key={camada.id} value={camada.id}>
              {camada.rotulo}
            </option>
          ))}
        </select>
      </label>
    </div>
  );
}

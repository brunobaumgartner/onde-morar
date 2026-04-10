import type { AppConfig } from "@/lib/types";

type Props = {
  config: AppConfig;
  onChange: (config: AppConfig) => void;
  onSalvar: () => void;
  salvando: boolean;
};

export function PainelConfiguracao({ config, onChange, onSalvar, salvando }: Props) {
  return (
    <details className="painel configuracao">
      <summary>Configuracao</summary>
      <label className="campo-formulario">
        Nome do projeto
        <input
          value={config.nome_projeto}
          onChange={(event) => onChange({ ...config, nome_projeto: event.target.value })}
        />
      </label>
      <label className="campo-formulario">
        Estado
        <input value={config.estado} onChange={(event) => onChange({ ...config, estado: event.target.value })} />
      </label>
      <label className="campo-formulario">
        Fonte de dados
        <select
          value={config.fonte_dados}
          onChange={(event) => onChange({ ...config, fonte_dados: event.target.value })}
        >
          <option value="mock">Mock local</option>
          <option value="etl">ETL importado</option>
          <option value="api">API externa</option>
        </select>
      </label>
      <button className="botao-secundario" type="button" onClick={onSalvar} disabled={salvando}>
        {salvando ? "Salvando..." : "Salvar configuracao"}
      </button>
    </details>
  );
}

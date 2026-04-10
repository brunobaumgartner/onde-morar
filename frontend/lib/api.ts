import type { AppConfig, CamadaMapa, ConsultaScore, HeatmapPoint, Municipio, Regiao } from "./types";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

async function requisicao<T>(caminho: string, init?: RequestInit): Promise<T> {
  const resposta = await fetch(`${API_URL}${caminho}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...init?.headers,
    },
  });

  if (!resposta.ok) {
    throw new Error(`Erro na API: ${resposta.status}`);
  }

  return resposta.json();
}

export function listarRegioes(params?: { tipo_regiao?: string; municipio?: string; zoom?: number }) {
  const busca = new URLSearchParams();
  if (params?.tipo_regiao) busca.set("tipo_regiao", params.tipo_regiao);
  if (params?.municipio) busca.set("municipio", params.municipio);
  if (params?.zoom) busca.set("zoom", String(params.zoom));
  const query = busca.toString();
  return requisicao<Regiao[]>(`/api/regioes${query ? `?${query}` : ""}`);
}

export function calcularScore(consulta: ConsultaScore) {
  return requisicao<Regiao[]>("/api/score/calcular", {
    method: "POST",
    body: JSON.stringify(consulta),
  });
}

export function listarHeatmap(consulta: ConsultaScore) {
  const busca = new URLSearchParams();
  if (consulta.tipo_regiao) busca.set("tipo_regiao", consulta.tipo_regiao);
  if (consulta.municipio) busca.set("municipio", consulta.municipio);
  if (consulta.zoom) busca.set("zoom", String(consulta.zoom));
  busca.set("peso_seguranca", String(consulta.pesos.seguranca));
  busca.set("peso_transporte", String(consulta.pesos.transporte));
  busca.set("peso_preco", String(consulta.pesos.preco));
  busca.set("peso_comercio", String(consulta.pesos.comercio));
  busca.set("peso_saude", String(consulta.pesos.saude));
  busca.set("filtro_seguranca", String(consulta.filtros_ativos.seguranca));
  busca.set("filtro_transporte", String(consulta.filtros_ativos.transporte));
  busca.set("filtro_preco", String(consulta.filtros_ativos.preco));
  busca.set("filtro_comercio", String(consulta.filtros_ativos.comercio));
  busca.set("filtro_saude", String(consulta.filtros_ativos.saude));
  return requisicao<HeatmapPoint[]>(`/api/heatmap?${busca.toString()}`);
}

export function obterRegiao(id: number) {
  return requisicao<Regiao>(`/api/regioes/${id}`);
}

export function listarMunicipios() {
  return requisicao<Municipio[]>("/api/municipios");
}

export function listarCamadas() {
  return requisicao<CamadaMapa[]>("/api/camadas");
}

export function obterConfig() {
  return requisicao<AppConfig>("/api/config");
}

export function salvarConfig(config: AppConfig) {
  return requisicao<AppConfig>("/api/config", {
    method: "PUT",
    body: JSON.stringify(config),
  });
}

// Compatibilidade para componentes antigos durante refatoracoes incrementais.
export const getConfig = obterConfig;
export const getDetalhe = obterRegiao;
export const getRegioes = listarRegioes;
export const recalcularScore = (pesos: AppConfig["pesos"]) =>
  calcularScore({
    pesos: {
      seguranca: pesos.peso_seg,
      transporte: pesos.peso_transp,
      preco: pesos.peso_preco,
      comercio: pesos.peso_comercio,
      saude: pesos.peso_saude,
    },
    filtros_ativos: {
      seguranca: true,
      transporte: true,
      preco: true,
      comercio: true,
      saude: true,
    },
    tipo_regiao: "regiao_analitica",
  });
export const getHeatmap = () =>
  requisicao<HeatmapPoint[]>("/api/heatmap").then((pontos) =>
    pontos.map((ponto) => ({
      ...ponto,
      latitude: ponto.latitude,
      longitude: ponto.longitude,
    }))
  );

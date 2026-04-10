import type { Geometry } from "geojson";

export type PesosLegados = {
  peso_seg: number;
  peso_transp: number;
  peso_preco: number;
  peso_comercio: number;
  peso_saude: number;
};

export type PesosScore = {
  seguranca: number;
  transporte: number;
  preco: number;
  comercio: number;
  saude: number;
};

export type FiltrosAtivos = {
  seguranca: boolean;
  transporte: boolean;
  preco: boolean;
  comercio: boolean;
  saude: boolean;
};

export type TipoVisualizacao = "municipios" | "regioes" | "heatmap" | "celulas";

export type Regiao = {
  id: number;
  nome: string;
  tipo_regiao: "municipio" | "regiao_analitica" | "celula_mapa";
  municipio: string;
  geometria: Geometry;
  centro_latitude: number;
  centro_longitude: number;
  ativa: boolean;
  id_score: number;
  score_seguranca: number;
  score_transporte: number;
  score_preco: number;
  score_comercio: number;
  score_saude: number;
  score_final_base: number;
  score_final: number;
  data_referencia: string;
};

export type HeatmapPoint = {
  id: number;
  latitude: number;
  longitude: number;
  intensidade: number;
};

export type Municipio = {
  nome: string;
  centro_latitude: number;
  centro_longitude: number;
};

export type CamadaMapa = {
  id: TipoVisualizacao;
  rotulo: string;
  tipo_regiao: Regiao["tipo_regiao"];
  modo: "poligono" | "heatmap";
};

export type MapConfig = {
  centro_lat: number;
  centro_lng: number;
  zoom: number;
};

export type AppConfig = {
  nome_projeto: string;
  estado: string;
  municipios: string;
  fonte_dados: string;
  pesos: PesosLegados;
  mapa: MapConfig;
};

export type ConsultaScore = {
  pesos: PesosScore;
  filtros_ativos: FiltrosAtivos;
  tipo_regiao?: string | null;
  municipio?: string | null;
  zoom?: number | null;
};

export type EstadoFiltros = {
  municipio: string;
  tipoVisualizacao: TipoVisualizacao;
  pesos: PesosScore;
  filtrosAtivos: FiltrosAtivos;
};

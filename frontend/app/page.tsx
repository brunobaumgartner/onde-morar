"use client";

import dynamic from "next/dynamic";
import { useEffect, useMemo, useState } from "react";
import { LegendaMapa } from "@/components/LegendaMapa";
import { PainelConfiguracao } from "@/components/PainelConfiguracao";
import { PainelFiltros } from "@/components/PainelFiltros";
import { ResumoRegiao } from "@/components/ResumoRegiao";
import { SeletorVisualizacao } from "@/components/SeletorVisualizacao";
import {
  calcularScore,
  listarHeatmap,
  listarCamadas,
  listarMunicipios,
  obterConfig,
  obterRegiao,
  salvarConfig,
} from "@/lib/api";
import type { AppConfig, CamadaMapa, EstadoFiltros, HeatmapPoint, Municipio, Regiao } from "@/lib/types";

const MapaAnalitico = dynamic(() => import("@/components/MapaAnalitico").then((mod) => mod.MapaAnalitico), {
  ssr: false,
});

const filtrosPadrao: EstadoFiltros = {
  municipio: "",
  tipoVisualizacao: "regioes",
  pesos: {
    seguranca: 1,
    transporte: 1,
    preco: 1,
    comercio: 1,
    saude: 1,
  },
  filtrosAtivos: {
    seguranca: true,
    transporte: true,
    preco: true,
    comercio: true,
    saude: true,
  },
};

const configPadrao: AppConfig = {
  nome_projeto: "Onde Morar",
  estado: "RJ",
  municipios: "Belford Roxo, Duque de Caxias, Nova Iguacu, Rio de Janeiro, Sao Goncalo",
  fonte_dados: "mock",
  pesos: {
    peso_seg: 1,
    peso_transp: 1,
    peso_preco: 1,
    peso_comercio: 1,
    peso_saude: 1,
  },
  mapa: {
    centro_lat: -22.86,
    centro_lng: -43.28,
    zoom: 9,
  },
};

export default function Home() {
  const [config, setConfig] = useState<AppConfig>(configPadrao);
  const [filtros, setFiltros] = useState<EstadoFiltros>(filtrosPadrao);
  const [municipios, setMunicipios] = useState<Municipio[]>([]);
  const [camadas, setCamadas] = useState<CamadaMapa[]>([]);
  const [regioes, setRegioes] = useState<Regiao[]>([]);
  const [pontosHeatmap, setPontosHeatmap] = useState<HeatmapPoint[]>([]);
  const [regiaoSelecionada, setRegiaoSelecionada] = useState<Regiao | null>(null);
  const [salvandoConfiguracao, setSalvandoConfiguracao] = useState(false);
  const [erro, setErro] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([obterConfig(), listarMunicipios(), listarCamadas()])
      .then(([configuracao, municipiosData, camadasData]) => {
        setConfig(configuracao);
        setMunicipios(municipiosData);
        setCamadas(camadasData);
        setFiltros((estadoAtual) => ({
          ...estadoAtual,
          pesos: {
            seguranca: configuracao.pesos.peso_seg,
            transporte: configuracao.pesos.peso_transp,
            preco: configuracao.pesos.peso_preco,
            comercio: configuracao.pesos.peso_comercio,
            saude: configuracao.pesos.peso_saude,
          },
        }));
      })
      .catch(() => setErro("Nao foi possivel carregar a configuracao inicial."));
  }, []);

  useEffect(() => {
    aplicarFiltros(filtros);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [camadas.length]);

  const camadaAtual = useMemo(
    () => camadas.find((camada) => camada.id === filtros.tipoVisualizacao),
    [camadas, filtros.tipoVisualizacao]
  );

  const centroMapa: [number, number] = useMemo(() => {
    const municipioSelecionado = municipios.find((municipio) => municipio.nome === filtros.municipio);
    if (municipioSelecionado) {
      return [municipioSelecionado.centro_latitude, municipioSelecionado.centro_longitude];
    }
    return [config.mapa.centro_lat, config.mapa.centro_lng];
  }, [config.mapa.centro_lat, config.mapa.centro_lng, filtros.municipio, municipios]);

  const zoomMapa = filtros.municipio ? 11 : config.mapa.zoom;

  function montarConsulta(estadoFiltros: EstadoFiltros) {
    const tipoRegiao =
      estadoFiltros.tipoVisualizacao === "municipios"
        ? "municipio"
        : estadoFiltros.tipoVisualizacao === "celulas"
          ? "celula_mapa"
          : "regiao_analitica";

    return {
      pesos: estadoFiltros.pesos,
      filtros_ativos: estadoFiltros.filtrosAtivos,
      tipo_regiao: tipoRegiao,
      municipio: estadoFiltros.municipio || null,
      zoom: zoomMapa,
    };
  }

  async function aplicarFiltros(estadoFiltros = filtros) {
    if (camadas.length === 0) return;
    setErro(null);
    try {
      const consulta = montarConsulta(estadoFiltros);
      const [regioesCalculadas, pontosCalculados] = await Promise.all([
        calcularScore(consulta),
        listarHeatmap(consulta),
      ]);
      setRegioes(regioesCalculadas);
      setPontosHeatmap(pontosCalculados);
      setRegiaoSelecionada((selecionada) =>
        selecionada ? regioesCalculadas.find((regiao) => regiao.id === selecionada.id) ?? null : null
      );
    } catch {
      setErro("Nao foi possivel aplicar os filtros.");
    }
  }

  function atualizarFiltros(novosFiltros: EstadoFiltros) {
    setFiltros(novosFiltros);
    if (novosFiltros.municipio !== filtros.municipio) {
      setRegiaoSelecionada(null);
    }
  }

  function resetarFiltros() {
    const filtrosResetados = { ...filtrosPadrao };
    setFiltros(filtrosResetados);
    setRegiaoSelecionada(null);
    aplicarFiltros(filtrosResetados);
  }

  async function selecionarRegiao(id: number) {
    const detalhe = await obterRegiao(id);
    setRegiaoSelecionada(detalhe);
  }

  async function gravarConfiguracao() {
    setSalvandoConfiguracao(true);
    setErro(null);
    try {
      const configuracaoSalva = await salvarConfig({
        ...config,
        pesos: {
          peso_seg: filtros.pesos.seguranca,
          peso_transp: filtros.pesos.transporte,
          peso_preco: filtros.pesos.preco,
          peso_comercio: filtros.pesos.comercio,
          peso_saude: filtros.pesos.saude,
        },
        mapa: {
          centro_lat: centroMapa[0],
          centro_lng: centroMapa[1],
          zoom: zoomMapa,
        },
      });
      setConfig(configuracaoSalva);
    } catch {
      setErro("Nao foi possivel salvar a configuracao.");
    } finally {
      setSalvandoConfiguracao(false);
    }
  }

  return (
    <main className="layout-analitico">
      <aside className="painel-lateral" aria-label="Painel de analise">
        <div className="marca">
          <span>{config.estado}</span>
          <h1>{config.nome_projeto}</h1>
          <p>Analise geografica multicriterio para moradia.</p>
        </div>

        <SeletorVisualizacao filtros={filtros} municipios={municipios} camadas={camadas} onChange={atualizarFiltros} />
        <PainelFiltros filtros={filtros} onChange={atualizarFiltros} onAplicar={() => aplicarFiltros()} onResetar={resetarFiltros} />
        <LegendaMapa />
        <ResumoRegiao regiao={regiaoSelecionada} />
        <PainelConfiguracao
          config={config}
          onChange={setConfig}
          onSalvar={gravarConfiguracao}
          salvando={salvandoConfiguracao}
        />
        {erro && <p className="mensagem-erro">{erro}</p>}
      </aside>

      <MapaAnalitico
        regioes={regioes}
        heatmap={pontosHeatmap}
        centro={centroMapa}
        zoom={zoomMapa}
        tipoVisualizacao={camadaAtual?.id ?? filtros.tipoVisualizacao}
        onSelecionarRegiao={selecionarRegiao}
      />
    </main>
  );
}

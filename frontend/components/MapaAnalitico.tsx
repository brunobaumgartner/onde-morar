"use client";

import "leaflet/dist/leaflet.css";
import L from "leaflet";
import { useEffect } from "react";
import { GeoJSON, MapContainer, Popup, TileLayer, Tooltip, useMap } from "react-leaflet";
import type { Feature } from "geojson";
import type { HeatmapPoint, Regiao, TipoVisualizacao } from "@/lib/types";

type Props = {
  regioes: Regiao[];
  heatmap: HeatmapPoint[];
  centro: [number, number];
  zoom: number;
  tipoVisualizacao: TipoVisualizacao;
  onSelecionarRegiao: (id: number) => void;
};

function CamadaHeatmap({ pontos, visivel }: { pontos: HeatmapPoint[]; visivel: boolean }) {
  const mapa = useMap();

  useEffect(() => {
    if (!visivel) return;

    let camada: L.Layer | null = null;
    let cancelado = false;

    async function adicionarCamadaHeatmap() {
      window.L = L;
      await import("leaflet.heat");
      if (cancelado) return;

      camada = L.heatLayer(
        pontos.map((ponto) => [ponto.latitude, ponto.longitude, ponto.intensidade]),
        {
          radius: 42,
          blur: 28,
          minOpacity: 0.32,
          gradient: {
            0.2: "#2563eb",
            0.45: "#22c55e",
            0.7: "#f59e0b",
            1.0: "#dc2626",
          },
        }
      );
      camada.addTo(mapa);
    }

    adicionarCamadaHeatmap();

    return () => {
      cancelado = true;
      camada?.removeFrom(mapa);
    };
  }, [mapa, pontos, visivel]);

  return null;
}

function AplicarCentroMapa({ centro, zoom }: { centro: [number, number]; zoom: number }) {
  const mapa = useMap();

  useEffect(() => {
    mapa.setView(centro, zoom);
  }, [centro, mapa, zoom]);

  return null;
}

export function MapaAnalitico({ regioes, heatmap, centro, zoom, tipoVisualizacao, onSelecionarRegiao }: Props) {
  const mostrarHeatmap = tipoVisualizacao === "heatmap";

  return (
    <section className="area-mapa" aria-label="Mapa analitico do Rio de Janeiro">
      <MapContainer center={centro} zoom={zoom} scrollWheelZoom className="mapa-leaflet">
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        <AplicarCentroMapa centro={centro} zoom={zoom} />
        <CamadaHeatmap pontos={heatmap} visivel={mostrarHeatmap} />
        {!mostrarHeatmap &&
          regioes.map((regiao) => (
            <GeoJSON
              key={`${regiao.id}-${regiao.score_final}`}
              data={montarFeature(regiao)}
              style={{
                color: "#111827",
                weight: 1,
                fillColor: corPorScore(regiao.score_final),
                fillOpacity: 0.42,
              }}
              eventHandlers={{
                click: () => onSelecionarRegiao(regiao.id),
              }}
            >
              <Tooltip sticky>
                <strong>{regiao.nome}</strong>
                <br />
                {regiao.municipio}
                <br />
                Score {regiao.score_final.toFixed(1)}
                <br />
                Seg {regiao.score_seguranca.toFixed(0)} | Transp {regiao.score_transporte.toFixed(0)} | Preco{" "}
                {regiao.score_preco.toFixed(0)}
              </Tooltip>
              <Popup>
                <strong>{regiao.nome}</strong>
                <br />
                {regiao.municipio}
                <br />
                Score atual: {regiao.score_final.toFixed(1)}
              </Popup>
            </GeoJSON>
          ))}
      </MapContainer>
    </section>
  );
}

function montarFeature(regiao: Regiao): Feature {
  return {
    type: "Feature",
    properties: { id: regiao.id, nome: regiao.nome },
    geometry: regiao.geometria,
  };
}

function corPorScore(score: number) {
  if (score >= 78) return "#dc2626";
  if (score >= 70) return "#f59e0b";
  if (score >= 62) return "#22c55e";
  return "#2563eb";
}

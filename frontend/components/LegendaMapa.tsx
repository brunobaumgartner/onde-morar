export function LegendaMapa() {
  const itens = [
    ["Baixo", "#2563eb"],
    ["Medio", "#22c55e"],
    ["Alto", "#f59e0b"],
    ["Muito alto", "#dc2626"],
  ];

  return (
    <div className="painel legenda">
      <h2>Legenda</h2>
      {itens.map(([rotulo, cor]) => (
        <div key={rotulo}>
          <span style={{ background: cor }} />
          <p>{rotulo}</p>
        </div>
      ))}
    </div>
  );
}

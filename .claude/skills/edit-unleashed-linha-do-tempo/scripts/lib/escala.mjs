// Escala de tempo dos parametros de um efeito quando a peça dura outra coisa que a duração do modelo (k = duração da peça / duração do modelo).
// escalaT: o mapa T (chave -> segundo, ou lista de [palavra, ini, fim]).
export const escalaT = (T, k) => Object.fromEntries(Object.entries(T || {}).map(([a, v]) => [a, Array.isArray(v) ? v.map((w) => [w[0], ...w.slice(1).map((x) => +(x * k).toFixed(3))]) : +(v * k).toFixed(3)]));

// OPR-483 (C): "trechos" (zoom-fala etc.) guardam de/ate como chave de T (já escalada) OU como número em segundos. O número
// ficava no valor do modelo (ate: 6.0 numa peça de 1,7 s passava do fim). Aqui o número também é escalado; chave de T fica como está.
export const escalaTrechos = (trechos, k) => (trechos || []).map((t) => {
  const o = { ...t };
  for (const campo of ['de', 'ate']) if (typeof o[campo] === 'number') o[campo] = +(o[campo] * k).toFixed(3);
  return o;
});

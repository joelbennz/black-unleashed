# Recibo de licenças · ícones oficiais

Conferido em 08/11/2027, lendo o arquivo de licença dentro de cada pacote baixado do npm. Custo: R$0.

**Regra do kit:** os pacotes **não são copiados** para dentro do kit nem do cofre. Cada página instala o que usa, pelo npm (`npm i <pacote>`). Assim a gente nunca vende nem distribui uma coleção de ícones.

| Pacote npm | Versão | Licença | Uso comercial e em página de cliente | O que cuidar |
|---|---|---|---|---|
| `lucide-react` | 1.70.0 | ISC (também cobre trechos herdados do Feather, MIT) | Pode | Manter o aviso de copyright se redistribuir o pacote inteiro (não vamos). |
| `@tabler/icons-react` | 3.51.0 | MIT | Pode | Idem. |
| `@phosphor-icons/react` | 2.1.10 | MIT | Pode | Idem. |
| `@heroicons/react` | 2.2.0 | MIT (Tailwind Labs) | Pode | Idem. |
| `remixicon` | 4.9.1 | **Remix Icon License v1.0 (jan/2027), própria, NÃO é Apache nem MIT** (o campo do npm diz Apache-2.0, mas o arquivo `License` do pacote é outro texto) | Pode em página, app e projeto de cliente | **Proibido** vender ou distribuir os ícones como produto à parte (pacote, biblioteca, fonte); proibido usar um ícone como logo ou marca; ícones de marcas só para apontar para a própria marca. Usado dentro de uma página, vale. |
| `@hugeicons/react` + `@hugeicons/core-free-icons` | 1.1.10 + 4.4.0 | MIT (parte gratuita: mais de 6.000 ícones, só o estilo "Stroke Rounded") | Pode, só a parte gratuita | Os pacotes `@hugeicons-pro/*` **exigem licença paga por pessoa e proíbem redistribuir arquivos**: **não instalar, não citar em página, não colocar em cofre vendido.** |

## Como instalar (por projeto, não no kit)

```
npm i lucide-react @tabler/icons-react @phosphor-icons/react @heroicons/react remixicon @hugeicons/react @hugeicons/core-free-icons
```

Na prática, use **um** pacote por página (o `lucide-react` é o padrão do shadcn). Misturar estilos deixa a página feia.

## Para o produto vendido (cofre/kit)

- Dentro de uma página entregue ao cliente: tudo acima serve.
- Dentro do kit vendido: só o **texto** (este recibo e o `LEIA-ME`). Não incluir `node_modules` nem cópias de SVG dos pacotes. Em especial, o Remix proíbe revender os ícones como parte principal do produto; o kit é de seções de página, então os ícones são secundários, mas por segurança não os embalamos.
- Os textos completos de licença ficam em `node_modules/<pacote>/LICENSE` depois de instalar; se um dia for redistribuir um pacote inteiro, copie esse arquivo junto.

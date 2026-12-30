"""Peças de banco que saíram do produto e a que entrou no lugar. Sem dependências: dá para rodar com qualquer python3.
A tabela é o base/pecas-trocadas.json, a mesma que o Edit Unleashed lê (edit-unleashed-linha-do-tempo/scripts/lib/catalogo_local.mjs)
e que a limpeza do banco usa (instalar.py banco-trocar):
  {"trocas": {"Banco-X/pasta/antiga.ext": {"novo": "Banco-Estudio/pasta/nova.ext", "sha256": "...", "bytes": 0}},
   "novas": {"Banco-Estudio/pasta/nova.ext": {"sha256": "...", "bytes": 0}}}
Projeto de aluno que ainda cita a peça antiga, pelo nome, pelo código ou pelo caminho, recebe a nova.
Pelo nome e pelo caminho, a antiga vale enquanto existir no computador; pelo código (aliases.json), já vale a nova."""
import json
import re
from pathlib import Path, PurePosixPath

TABELA = Path(__file__).resolve().parent.parent / "base" / "pecas-trocadas.json"
_lida = {}
COMO_TRAZER = ("Se a peça é do banco e não veio na instalação, peça ao Claude: \"baixa o banco de mídia completo\" "
               "(ícone 3D ou trilha pode não vir nele: use um parecido que já está instalado). "
               "Se o banco deste computador é de uma versão anterior: \"atualiza o banco de mídia\"")


def trocas(tabela=None):
    """{caminho antigo: ficha da troca}, com caminhos "Banco-X/...". Sem a tabela, vazio."""
    arq = Path(tabela or TABELA)
    if arq not in _lida:
        try:
            _lida[arq] = json.loads(arq.read_text(encoding="utf-8")).get("trocas", {})
        except (OSError, ValueError):
            _lida[arq] = {}
    return _lida[arq]


def caminho_novo(caminho, tabela=None):
    """"Banco-X/pasta/antiga.ext" -> "Banco-Estudio/pasta/nova.ext"; None se a peça não foi trocada."""
    t = trocas(tabela).get(str(caminho).replace("\\", "/"))
    return t["novo"] if t else None


def arquivo_atual(caminho, tabela=None):
    """Caminho completo gravado num projeto (".../Bancos/Banco-X/pasta/antiga.ext"): se o arquivo saiu do banco, o da peça
    que entrou no lugar, na mesma pasta de bancos. Nos outros casos devolve o que recebeu."""
    s = str(caminho)
    m = None if Path(s).expanduser().exists() else re.match(r"^(?:.*[\\/])?(Banco-[A-Za-z]+[\\/].+)$", s)
    novo = caminho_novo(m.group(1), tabela) if m else None
    if not novo:
        return s
    base = Path(s[:m.start(1)])                  # pasta de nível (Bancos/Banco-Completa/) só com o Banco-Premium: a nova fica no banco principal, acima
    acima = base.parent / novo
    return str(acima if base.name.startswith("Banco-") and not (base / novo).exists() and acima.exists() else base / novo)


def nome_atual(nome, existentes, tabela=None):
    """Nome (arquivo sem extensão) que vale hoje: o próprio, se está no catálogo; senão, o da peça que entrou no lugar."""
    if nome in existentes or not isinstance(nome, str):
        return nome
    for antigo, t in trocas(tabela).items():
        if PurePosixPath(antigo).stem == nome:
            novo = PurePosixPath(t["novo"]).stem
            if novo in existentes:
                return novo
    return nome

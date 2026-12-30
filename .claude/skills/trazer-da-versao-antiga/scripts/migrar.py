#!/usr/bin/env python3
"""migrar.py · motor da skill trazer-da-versao-antiga.

Traz para este cofre (versão 10) o que é da pessoa num BLACK UNLEASHED das versões 6 a 9 instalado no mesmo computador.
É uma CÓPIA: a pasta antiga só é lida, nunca alterada. Pode rodar de novo: o que já veio é pulado.

  python3 migrar.py achar                         onde estão as pastas antigas deste computador
  python3 migrar.py inventario --antigo <pasta>   o que existe lá, em números
  python3 migrar.py trazer --antigo <pasta> [--simular] [--soltos-em "<Negocio>"] [--midia copiar]
  python3 migrar.py pendencias                    o que ainda precisa ser convertido pelo Claude
  python3 migrar.py feito <id>                    marca uma pendência como convertida
  python3 migrar.py conferir                      conferência final
  python3 migrar.py orquestrador                  sinais do Orquestrador antigo (painel) neste computador
  python3 migrar.py relatorio                     relatório da migração para mandar ao suporte: só números e mensagens, sem nomes nem conteúdo

Rode da raiz do cofre novo (ou passe --cofre). No Windows, `py -3` ou `python` no lugar de `python3`. Só biblioteca padrão.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shlex
import shutil
import socket
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HOJE = datetime.date.today().isoformat()
PESADO = 25 * 1024 * 1024                       # regra "cofre leve": acima disto não entra no cofre
IMAGEM_PESADA = 2 * 1024 * 1024
MIDIA = {".mp4", ".mov", ".m4v", ".avi", ".mkv", ".webm", ".mp3", ".m4a", ".wav", ".aac", ".flac", ".zip", ".rar", ".7z", ".psd"}
IMAGENS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".tif", ".tiff", ".heic"}
PULAR_PASTA = {"node_modules", ".venv", ".git", "__pycache__", ".obsidian", "_backup"}
ORIENTACAO = re.compile(r"^_LEIA-ME.*\.md$")    # arquivo de orientação do molde antigo: leva o e-mail do comprador, não vem
LICENCA = re.compile(r"Licença de uso pessoal e intransferível")
GUARDA = "_Arquivo/Do-cofre-antigo"             # onde os originais ficam, dentro de cada negócio
PASTAS_DE_PROJETO = ("00-Direcao", "01-Inteligencia", "02-Estrategia", "02-Pautas", "03-Calendario", "04-Entregas", "05-Resultados", "Entregas", "Materiais")
# pasta antiga de 04-Entregas → tipo novo (o vocabulário do molde Peca.md)
PASTA_ANTIGA = {"criativos": "anuncio", "anuncios": "anuncio", "pagina": "pagina", "paginas": "pagina", "vsl": "vsl", "email": "email", "emails": "email",
                "whatsapp": "whatsapp", "reels": "video-curto", "carrosseis": "carrossel", "carrossel": "carrossel", "posts": "texto", "stories": "stories",
                "video": "video-curto", "videos": "video-curto", "conteudo": "texto"}
TIPO_ANTIGO = {"anuncio": "anuncio", "criativo": "anuncio", "pagina": "pagina", "vsl": "vsl", "email": "email", "whatsapp": "whatsapp", "reels": "video-curto",
               "video": "video-curto", "video-curto": "video-curto", "video-longo": "video-longo", "carrossel": "carrossel", "post": "texto", "copy": "texto",
               "texto": "texto", "imagem": "imagem", "stories": "stories"}
PASTA_DO_TIPO = {"anuncio": "Anuncios", "pagina": "Paginas", "vsl": "VSL", "email": "Email", "whatsapp": "WhatsApp", "video-curto": "Video-Curto",
                 "video-longo": "Video-Longo", "carrossel": "Carrossel", "imagem": "Imagem", "texto": "Texto", "stories": "Stories"}
SO_DE_CONTEUDO = {"video-curto", "video-longo", "carrossel", "imagem", "texto", "stories"}   # num projeto de Oferta, estes moram em 4-Entregas/Conteudo
GENERICO = {"copy", "texto", "post"}                 # no cofre antigo quase toda peça dizia "tipo: copy": não diz o formato, então não vence a pasta nem o nome
NOME_DIZ = (("anuncio", "anuncio"), ("criativo", "anuncio"), ("pagina", "pagina"), ("vsl", "vsl"), ("email", "email"), ("whatsapp", "whatsapp"),
            ("carrossel", "carrossel"), ("reels", "video-curto"), ("stories", "stories"), ("imagem", "imagem"))   # "2027-10-22-anuncio-a1-...md" → anuncio


def tipo_da_peca(sub, tipo_cab, nome):
    """O tipo novo de uma peça antiga. Ordem: cabeçalho que diz o formato; pasta antiga que diz o formato; a primeira palavra do nome, depois da data
    ("2027-10-22-anuncio-a1.md" → anuncio; palavra no meio do título é assunto, não formato); cabeçalho ou pasta genéricos; texto."""
    cab, pasta = tipo_cab.lower(), PASTA_ANTIGA.get(sub.lower(), "")
    if cab in TIPO_ANTIGO and cab not in GENERICO:
        return TIPO_ANTIGO[cab]
    if pasta and pasta != "texto":
        return pasta
    primeira = (re.split(r"[-_ .]+", re.sub(r"^\d{4}-\d{2}-\d{2}[-_ ]*", "", nome.lower())) or [""])[0]
    return dict(NOME_DIZ).get(primeira) or TIPO_ANTIGO.get(cab) or pasta or "texto"


def posix(p):
    return str(p).replace("\\", "/")


def ler_json(p, padrao=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def casa():
    return Path(os.environ.get("BLACK_UNLEASHED_HOME") or Path.home() / ".black-unleashed")


def achar_cofre(arg):
    cofre = Path(arg or ".").expanduser().resolve()
    if not isinstance((ler_json(cofre / "_Sistema" / "manifesto.json") or {}).get("arquivos"), dict):
        sys.exit(f"PAREI: {posix(cofre)} não é um BLACK UNLEASHED versão 10 instalado. Rode da raiz do cofre novo (a pasta que tem o CLAUDE.md), ou passe --cofre.")
    return cofre


def e_antigo(p):
    """BLACK UNLEASHED das versões 6 a 9: tem a marca do instalador antigo. O versao.json só vale como sinal onde não há o instalador novo."""
    p = Path(p)
    if not p.is_dir() or (p / "_Sistema" / "manifesto.json").is_file():
        return False
    if (p / ".cofre-semente").is_file():
        return True
    if (p / ".claude" / "skills" / "instalar-black-unleashed").exists():
        return False
    d = ler_json(p / "_Sistema" / "versao.json")
    return isinstance(d, dict) and bool((d.get("pacotes") or {}).get("front")) and (p / "02-Projetos").is_dir()


def versao_antiga(p):
    try:
        for linha in (Path(p) / ".cofre-semente").read_text(encoding="utf-8", errors="replace").splitlines():
            if linha.startswith("versao="):
                return linha[7:].strip()
    except OSError:
        pass
    d = ler_json(Path(p) / "_Sistema" / "versao.json")
    return str(((d or {}).get("pacotes") or {}).get("front") or "") if isinstance(d, dict) else ""


def cofre_do_registro(p):
    """Caminho do cofre num registro do instalador antigo (linha COFRE=...). No Mac ele grava com aspas ou com barra invertida antes do espaço."""
    try:
        for linha in Path(p).read_text(encoding="utf-8", errors="replace").splitlines():
            if linha.startswith("COFRE="):
                v = linha[6:].strip()
                if os.name != "nt" and (v[:1] in ("'", '"') or "\\" in v):
                    try:
                        v = (shlex.split(v) or [""])[0]
                    except ValueError:
                        pass
                return Path(v) if v else None
    except OSError:
        pass
    return None


def antigos():
    cand = [Path(i["pasta"]) for i in ((ler_json(casa() / "cofre-antigo.json") or {}).get("cofres") or []) if isinstance(i, dict) and i.get("pasta")]
    registros = [Path.home() / ".cofre-semente.env"]
    try:
        registros += sorted((casa() / "copias").glob("cofre-semente.env.*"))
    except OSError:
        pass
    cand += [c for c in (cofre_do_registro(r) for r in registros) if c]
    try:
        cand += sorted(x for x in (Path.home() / "Cofres").iterdir() if x.is_dir())
    except OSError:
        pass
    vistos, achados = set(), []
    for c in cand:
        try:
            k = str(c.expanduser().resolve())
        except OSError:
            continue
        if k not in vistos and e_antigo(k):
            vistos.add(k)
            achados.append(Path(k))
    return achados


def mesma_pasta(a, b):
    try:
        return os.path.samefile(a, b)
    except OSError:
        return str(a) == str(b)


def pasta_antiga(arg, cofre):
    if not arg:
        a = antigos()
        if len(a) != 1:
            sys.exit("PAREI: diga qual é a pasta antiga com --antigo \"<pasta>\" (rode `achar` para ver as que eu encontrei).")
        arg = a[0]
    antigo = Path(arg).expanduser().resolve()
    if not e_antigo(antigo):
        sys.exit(f"PAREI: {posix(antigo)} não parece um BLACK UNLEASHED das versões 6 a 9 (não achei a marca do instalador antigo).")
    if antigo == cofre or cofre in antigo.parents or antigo in cofre.parents:
        sys.exit("PAREI: a pasta antiga e o cofre novo precisam ser pastas separadas, uma fora da outra.")
    return antigo


# ───────────────────────── leitura da pasta antiga ─────────────────────────

def arquivos(base):
    """Arquivos que vêm: sem orientação nem molde antigo, sem pastas de programa e sem o que é oculto."""
    base = Path(base)
    if not base.is_dir():
        return
    for raiz, pastas, nomes in os.walk(base):
        pastas[:] = sorted(d for d in pastas if d not in PULAR_PASTA and not d.startswith(".next") and not d.startswith("_Modelo"))
        for n in sorted(nomes):
            if n.startswith(".") or ORIENTACAO.match(n) or n.startswith("_Modelo") or n == "Painel.base":
                continue
            yield Path(raiz) / n


def pesado(p):
    """Não entra no cofre: vídeo, áudio e pacote de qualquer tamanho, imagem acima de 2 MB, o resto acima de 25 MB (a mesma régua da skill arrumar-cofre)."""
    ext = p.suffix.lower()
    try:
        t = p.stat().st_size
    except OSError:
        return False
    return ext in MIDIA or (ext in IMAGENS and t > IMAGEM_PESADA) or t > PESADO


def tem_conteudo(p):
    return any(True for _ in arquivos(p)) if Path(p).is_dir() else Path(p).is_file()


def e_projeto(p):
    return p.is_dir() and any((p / x).exists() for x in PASTAS_DE_PROJETO)


def e_marca(p):
    return p.is_dir() and ((p / "_Identidade").is_dir() or (p / "_Base").is_dir() or any(e_projeto(x) for x in p.iterdir() if x.is_dir() and not x.name.startswith("_")))


def nome_limpo(n):
    n = re.sub(r"[\[\]<>{}:\"|?*]", "", n.strip()).replace(" ", "-")
    return re.sub(r"-{2,}", "-", n).strip("-.") or "Sem-nome"


def tipo_do_projeto(p):
    conteudo = (p / "02-Pautas").exists() or (p / "03-Calendario").exists() or (p / "00-Direcao" / "Linhas-Editoriais.md").exists()
    return ("Conteudo", "P.CT-") if conteudo else ("Oferta", "P.OF-")


def mapa(antigo, soltos_em=None):
    """[{negocio, origem (pasta da marca ou None), projetos: [{nome, origem, molde, prefixo}]}]"""
    raiz = antigo / "02-Projetos"
    negocios, soltos = [], []
    if raiz.is_dir():
        for d in sorted(x for x in raiz.iterdir() if x.is_dir()):
            if d.name.startswith("_") or d.name.startswith("Exemplo-"):
                continue
            if e_projeto(d) and not (d / "_Identidade").is_dir() and not (d / "_Base").is_dir():
                soltos.append(d)                                   # formato da versão 6: projeto direto em 02-Projetos
            elif e_marca(d):
                projs = [x for x in sorted(d.iterdir()) if x.is_dir() and not x.name.startswith("_") and e_projeto(x)]
                negocios.append({"negocio": nome_limpo(d.name), "origem": d, "projetos": projs})
    marcas_v6 = [x for x in sorted((antigo / "06-Marcas").iterdir()) if x.is_dir() and not x.name.startswith("_")] if (antigo / "06-Marcas").is_dir() else []
    if soltos or marcas_v6:
        nome = nome_limpo(soltos_em) if soltos_em else (nome_limpo(marcas_v6[0].name) if len(marcas_v6) == 1 else "Meu-Negocio")
        alvo = next((n for n in negocios if n["negocio"] == nome), None)
        if not alvo:
            alvo = {"negocio": nome, "origem": None, "projetos": []}
            negocios.append(alvo)
        alvo["projetos"] += soltos
        alvo["marcas_v6"] = marcas_v6
    usados = set()
    for n in negocios:                                              # duas marcas antigas com o mesmo nome limpo não podem cair na mesma pasta
        base, k = n["negocio"], 1
        while n["negocio"].lower() in usados:
            k += 1
            n["negocio"] = f"{base}-{k}"
        usados.add(n["negocio"].lower())
        prontos, nomes = [], set()
        for p in n["projetos"]:
            molde, prefixo = tipo_do_projeto(p)
            base = nome_limpo(p.name)
            nome = base if re.match(r"^P\.(OF|CT|PD)-", base) else prefixo + base
            k, original = 1, nome
            while nome.lower() in nomes:
                k += 1
                nome = f"{original}-{k}"
            nomes.add(nome.lower())
            prontos.append({"nome": nome, "base": re.sub(r"^P\.(OF|CT|PD)-", "", nome), "guarda": re.sub(r"^P\.(OF|CT|PD)-", "", nome), "origem": p, "molde": molde})
        n["projetos"] = prontos
    return negocios


def pasta_de_midia(pasta):
    cfg = pasta / "_Sistema" / "config.md"
    try:
        for linha in cfg.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"^midia_dir:\s*(.+)$", linha.strip())
            if m:
                p = Path(m.group(1).strip().strip('"\'')).expanduser()
                return p if p.is_absolute() else (pasta / p)
    except OSError:
        pass
    irma = pasta.parent / (pasta.name + "-Midia")
    return irma if irma.is_dir() else None


def tamanho(p):
    total = 0
    for raiz, pastas, nomes in os.walk(p):
        pastas[:] = [d for d in pastas if d not in PULAR_PASTA]
        for n in nomes:
            try:
                total += (Path(raiz) / n).stat().st_size
            except OSError:
                pass
    return total


def legivel(b):
    for u in ("bytes", "KB", "MB", "GB"):
        if b < 1024 or u == "GB":
            return f"{b:.0f} {u}" if u in ("bytes", "KB") else f"{b:.1f} {u}".replace(".", ",")
        b /= 1024


def do_aluno(antigo, cofre, sub):
    """Skills ou agentes que a pessoa criou. Skills: as que o registro do produto antigo (_Sistema/skills-produto.json) não tem;
    sem registro, e nos agentes, as que não levam a linha da licença do produto. O que já existe no cofre novo não vem."""
    base, achados = antigo / ".claude" / sub, []
    if not base.is_dir():
        return achados
    produto = None
    if sub == "skills":
        try:
            produto = {x["nome"] for x in (ler_json(antigo / "_Sistema" / "skills-produto.json") or {})["skills"]}
        except (KeyError, TypeError):
            produto = None
    for d in sorted(base.iterdir()):
        if d.name.startswith(".") or (cofre / ".claude" / sub / d.name).exists():
            continue
        marco = (d / "SKILL.md") if d.is_dir() else d
        if sub == "skills" and not (d.is_dir() and marco.is_file()):
            continue
        if sub == "agents" and not (d.is_file() and d.suffix == ".md"):
            continue
        if produto is not None:
            if d.name not in produto:
                achados.append(d)
            continue
        try:
            if not LICENCA.search(marco.read_text(encoding="utf-8", errors="replace")):
                achados.append(d)
        except OSError:
            pass
    return achados


# ───────────────────────── gravação no cofre novo ─────────────────────────

def leia_me_por_ver(est):
    """[pasta antiga/arquivo] dos `_LEIA-ME` que parecem da pessoa e ainda não foram vistos."""
    campo_ = est.get("orientacao_sem_marca") or {}
    campo_ = campo_ if isinstance(campo_, dict) else {est.get("origem", ""): campo_}
    vistos = set(est.get("orientacao_vista", []))
    return [x for x in (posix(Path(o) / r) for o, lista in campo_.items() for r in lista) if x not in vistos]


def orientacao_da_pessoa(antigo):
    """`_LEIA-ME` que parece ser da pessoa: sem a linha da licença, num cofre em que os do produto a têm. Não vem sozinho (o motor pula todo `_LEIA-ME`): vira aviso."""
    com, sem = 0, []
    for raiz, pastas, nomes in os.walk(antigo):
        pastas[:] = [d for d in pastas if d not in PULAR_PASTA and not d.startswith((".", "_Modelo"))]
        for n in nomes:
            if not ORIENTACAO.match(n):
                continue
            try:
                marcado = bool(LICENCA.search((Path(raiz) / n).read_text(encoding="utf-8", errors="replace")))
            except OSError:
                continue
            if marcado:
                com += 1
            else:
                sem.append(posix((Path(raiz) / n).relative_to(antigo)))
    return sorted(sem) if com else []          # sem nenhum marcado não há como separar o da pessoa do que veio com o produto


def mudou_depois(est):
    """{pasta antiga: quantos arquivos de trabalho mudaram lá depois de trazer}. Sinal de que ela continua em uso (Orquestrador antigo, tarefa agendada
    ou conversa aberta nela). Cada pasta antiga tem a sua hora; migração feita antes de o motor anotar a hora conta só a partir do dia seguinte."""
    try:
        do_dia = datetime.datetime.fromisoformat(est.get("trazido_em", "")).timestamp() + 86400
    except ValueError:
        do_dia = None
    achados = {}
    for origem in est.get("guardas") or {est.get("origem", ""): 1}:
        quando = (est.get("trazido_ts") or {}).get(origem) or do_dia
        if not origem or not quando:
            continue
        n = 0
        for d in ("00-Entrada", "02-Projetos", "03-Validados", "04-Mercado"):
            for f in arquivos(Path(origem) / d):
                try:
                    n += f.stat().st_mtime > quando
                except OSError:
                    pass
        if n:
            achados[origem] = n
    return achados


def de_novo(est, origem):
    """O comando para buscar o que é novo de uma pasta antiga, com as mesmas opções da primeira vez."""
    solto = (est.get("soltos_em") or {}).get(origem)
    return f'trazer --antigo "{posix(origem)}"' + (f' --soltos-em "{solto}"' if solto else "")


class Trabalho:
    def __init__(self, cofre, antigo, simular):
        self.cofre, self.antigo, self.simular = cofre, antigo, simular
        self.dir = cofre / "06-Dados" / "Migracao"
        self.estado = ler_json(self.dir / "estado.json") or {}
        for k, v in (("copiados", {}), ("origens", {}), ("destinos", {}), ("do_molde", {}), ("pendencias", [])):
            self.estado.setdefault(k, v)
        ordem = self.estado.setdefault("guardas", {})
        mesma = next((k for k in ordem if mesma_pasta(k, antigo)), None)   # no Mac, a mesma pasta pode vir escrita com outra caixa
        if mesma is None:
            ordem[str(antigo)] = len(ordem) + 1
            mesma = str(antigo)
        self.antigo = antigo = Path(mesma)
        n = ordem[mesma]
        self.suf = "" if n == 1 else f"-{n}"          # segunda pasta antiga trazida para o mesmo cofre: guarda, pendências e mídia separadas
        self.guarda, self.velho, self.idsuf = GUARDA + self.suf, "Do-cofre-antigo" + self.suf, ("" if n == 1 else f"@{n}")
        self.novos, self.iguais, self.conflitos, self.pesados, self.erros, self.sem_gravar, self.renomeados = 0, 0, [], [], [], [], []
        self.reclassificadas = []

    def rel(self, p):
        return posix(Path(p).relative_to(self.cofre))

    def copiar(self, origem, destino, texto=None):
        """Copia um arquivo para o cofre novo. Nunca troca o que a pessoa mudou aqui, nem o que veio de OUTRO arquivo antigo:
        quando dois arquivos antigos caem no mesmo lugar, o segundo entra ao lado, com um número no nome."""
        origem, destino = Path(origem), Path(destino)
        try:
            if texto is None:
                if pesado(origem):
                    self.pesados.append(posix(origem))
                    return False
                try:
                    dados = origem.read_bytes()
                except OSError as e:
                    self.erros.append(f"{posix(origem)}: {e.strerror or e}")
                    return False
                if origem.suffix.lower() == ".md":
                    t = dados.decode("utf-8", errors="replace")
                    if LICENCA.search(t):                                # tira a linha da licença com o e-mail do comprador
                        dados = "\n".join(l for l in t.split("\n") if not LICENCA.search(l)).encode("utf-8")
            else:
                dados = texto.encode("utf-8")
            marca, fonte = hashlib.sha256(dados).hexdigest(), posix(origem)
            pedido = self.rel(destino)
            chave = self.estado["destinos"].get(f"{fonte} => {pedido}") or pedido
            n = 1
            while True:
                dono = self.estado["origens"].get(chave)
                alvo = self.cofre / chave
                if dono in (None, fonte):
                    if dono == fonte and not alvo.exists():
                        self.iguais += 1                                  # já tinha vindo e saiu do lugar (a pessoa ou a conversão moveu): não volta
                        return True
                    if not alvo.is_file():
                        break
                    atual = hashlib.sha256(alvo.read_bytes()).hexdigest()
                    if atual == marca:
                        self.estado["origens"].setdefault(chave, fonte)
                        self.iguais += 1
                        return True
                    if dono == fonte and atual == self.estado["copiados"].get(chave):
                        break                                             # o original mudou na pasta antiga depois da última vez: atualiza
                    if dono is None and atual == self.estado["do_molde"].get(chave):
                        break                                             # ainda é o molde como nasceu
                    if dono == fonte:
                        self.conflitos.append(posix(alvo))                # a pessoa mudou aqui: fica o dela
                        return False
                n += 1                                                    # o lugar é de outro arquivo: entra ao lado
                chave = posix(Path(pedido).with_name(f"{Path(pedido).stem}-{n}{Path(pedido).suffix}"))
            if chave != pedido:
                self.renomeados.append(chave)
                if not self.simular and chave not in self.estado.setdefault("renomeados", []):
                    self.estado["renomeados"].append(chave)
            self.novos += 1
            if not self.simular:
                alvo = self.cofre / chave
                alvo.parent.mkdir(parents=True, exist_ok=True)
                alvo.write_bytes(dados)
                self.estado["copiados"][chave], self.estado["origens"][chave] = marca, fonte
                self.estado["destinos"][f"{fonte} => {pedido}"] = chave
            return True
        except OSError as e:
            self.sem_gravar.append(f"{posix(destino)}: {e.strerror or e}")
            return False

    def copiar_arvore(self, origem, destino, menos=()):
        n = 0
        for f in arquivos(origem):
            rel = f.relative_to(origem)
            if rel.parts[0] in menos:
                continue
            n += bool(self.copiar(f, Path(destino) / rel))
        return n

    def molde(self, nome, destino, trocas):
        """Cria a pasta a partir do molde do produto (o mesmo que a skill novo-projeto usa) e preenche os nomes."""
        fonte = self.cofre / "_Sistema" / "Modelos" / "Projetos" / nome
        if destino.exists() or self.simular:
            return
        shutil.copytree(fonte, destino)
        for f in sorted(destino.rglob("*"), reverse=True):
            if "{{Produto}}" in f.name:
                f = f.rename(f.with_name(f.name.replace("{{Produto}}", trocas["{{Produto}}"])))
            if f.is_file() and f.suffix in (".md", ".base"):
                t = f.read_text(encoding="utf-8")
                for k, v in trocas.items():
                    t = t.replace(k, v)
                t = re.sub(r"^(criado|atualizado): \{\{AAAA-MM-DD\}\}$", lambda m: f"{m.group(1)}: {HOJE}", t, flags=re.M)
                t = t.replace('origem: "/novo-projeto"', 'origem: "trazido do cofre antigo"')
                f.write_text(t, encoding="utf-8")
            if f.is_file():
                self.estado["do_molde"][self.rel(f)] = hashlib.sha256(f.read_bytes()).hexdigest()
        self.gravar()

    def pendencia(self, ident, negocio, projeto, o_que, fontes, destino):
        ident += self.idsuf
        fontes = [f for f in fontes if (self.cofre / f).exists()]
        if not fontes or any(p["id"] == ident for p in self.estado["pendencias"]):
            return
        self.estado["pendencias"].append({"id": ident, "negocio": negocio, "projeto": projeto, "o_que": o_que, "fontes": fontes, "destino": destino, "feito": False})

    def gravar(self):
        if self.simular:
            return
        self.dir.mkdir(parents=True, exist_ok=True)
        (self.dir / "estado.json").write_text(json.dumps(self.estado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def cabecalho(texto):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", texto, flags=re.S)
    return (m.group(1).replace("\r", ""), texto[m.end():]) if m else (None, texto)


def campo(cab, nome):
    m = re.search(rf"^{nome}:\s*(.*)$", cab or "", flags=re.M)
    return m.group(1).strip().strip('"\'') if m else ""


def peca_convertida(texto, projeto, tipo, forcar_status=None):
    """Ajusta o cabeçalho da peça para o cofre novo: tipo no vocabulário novo, projeto novo e status. Devolve (texto, status)."""
    texto = texto.lstrip("﻿")
    cab, corpo = cabecalho(texto)
    if cab is None:
        st = forcar_status or "rascunho"
        return f'---\ntipo: "{tipo}"\nstatus: {st}\nprojeto: "{projeto}"\norigem: "trazido do cofre antigo"\n---\n' + texto, st
    status = forcar_status or campo(cab, "status") or "rascunho"
    linhas = [l for l in cab.split("\n") if not re.match(r"^(projeto|status|tipo):", l)]
    linhas = [f'tipo: "{tipo}"', f"status: {status}", f'projeto: "{projeto}"'] + linhas
    if status == "descartado":
        linhas += [f"arquivado: {HOJE}", 'motivo: "descartado no cofre antigo"']
    return "---\n" + "\n".join(linhas) + "\n---\n" + corpo, status


def trazer_entregas(t, origem, pdest, proj_ref, oferta):
    """04-Entregas (ou Entregas, na versão 6) → 4-Entregas/<pasta do tipo>/, com o cabeçalho ajustado.
    O tipo vem do cabeçalho da peça; sem ele, da pasta antiga. Num projeto de Oferta, o que é formato de conteúdo mora em Conteudo/."""
    ja_veio = {fonte: chave for chave, fonte in t.estado["origens"].items() if "/4-Entregas/" in chave and GUARDA not in chave}
    for f in arquivos(origem):
        partes = f.relative_to(origem).parts
        sub = partes[0] if len(partes) > 1 else ""
        if sub.lower() == "roteiros":
            continue                                                  # fica só na guarda: o roteiro passa a morar na peça (pendência)
        para_aprovar = sub == "_Para-Aprovar"
        resto = Path(*partes[1:]) if sub else Path(*partes)
        texto = None
        tipo_cab = ""
        if f.suffix.lower() == ".md":
            try:
                bruto = f.read_text(encoding="utf-8", errors="replace")
            except OSError as e:
                t.erros.append(f"{posix(f)}: {e.strerror or e}")
                continue
            texto = "\n".join(l for l in bruto.split("\n") if not LICENCA.search(l))
            tipo_cab = campo(cabecalho(texto.lstrip("\ufeff"))[0], "tipo")
        tipo = tipo_da_peca(sub, tipo_cab, f.name)
        pasta = "Conteudo" if (oferta and tipo in SO_DE_CONTEUDO) else PASTA_DO_TIPO[tipo]
        antes = ja_veio.get(posix(f))
        if texto is None:
            if antes and Path(antes).parent != Path(t.rel(pdest / "4-Entregas" / pasta / resto)).parent:
                t.iguais += 1                                         # veio antes, por uma regra de tipo mais antiga: não entra de novo em outra pasta
                continue
            t.copiar(f, pdest / "4-Entregas" / pasta / resto)
            continue
        novo, status = peca_convertida(texto, proj_ref, tipo, "em-revisao" if para_aprovar else None)
        base = (pdest / "_Arquivo" / "4-Entregas" / pasta) if status == "descartado" else (pdest / "4-Entregas" / pasta)
        if antes and Path(antes).parent != Path(t.rel(base / resto)).parent:   # veio antes para outra pasta (regra de tipo mais antiga, ou a pessoa moveu): não entra de novo
            t.iguais += 1
            if (t.cofre / antes).is_file() and "/_Arquivo/" not in antes and status != "descartado":
                t.reclassificadas.append(f"{antes} → {posix(Path(t.rel(base / resto)).parent)}/")
            continue
        t.copiar(f, base / resto, texto=novo)


def trazer_projeto(t, neg, proj, ndest):
    o, nome = proj["origem"], proj["nome"]
    pdest = ndest / nome
    ref = f"{neg['negocio']}/{nome}"
    t.molde(proj["molde"], pdest, {"{{pasta-do-negocio}}": neg["negocio"], "{{pasta-do-projeto}}": nome, "{{Nome do negócio}}": neg["negocio"].replace("-", " "),
                                  "{{Nome do projeto}}": proj["base"].replace("-", " "), "{{Produto}}": proj["base"]})
    guarda = ndest / t.guarda / proj["guarda"]
    t.copiar_arvore(o, guarda, menos=("Pagina",))                     # os originais ficam guardados; o código de página não entra no cofre
    for f in arquivos(o / "Pagina"):                                  # da pasta de página, só os documentos (a especificação) ficam na guarda
        if f.suffix.lower() == ".md":
            t.copiar(f, guarda / "Pagina" / f.relative_to(o / "Pagina"))
    gn = lambda *x: posix(Path("02-Projetos") / neg["negocio"] / t.guarda / proj["guarda"] / Path(*x))   # o original guardado, a partir da raiz do cofre
    for arq in ("Metas.md", "Decisoes.md"):
        if (o / "00-Direcao" / arq).is_file():
            t.copiar(o / "00-Direcao" / arq, pdest / "1-Direcao" / arq)
    for f in arquivos(o / "00-Direcao" / "Sprints"):
        t.copiar(f, pdest / "_Arquivo" / "1-Direcao" / "Sprints" / f.relative_to(o / "00-Direcao" / "Sprints"))
    for f in arquivos(o / "00-Direcao" / "Relatorios"):
        t.copiar(f, pdest / "5-Resultados" / f.relative_to(o / "00-Direcao" / "Relatorios"))
    t.copiar_arvore(o / "03-Calendario", pdest / "3-Estrategia" / "Calendario")
    for sub in ("04-Entregas", "Entregas"):
        trazer_entregas(t, o / sub, pdest, ref, proj["molde"] == "Oferta")
    t.copiar_arvore(o / "05-Resultados", pdest / "5-Resultados")
    t.copiar_arvore(o / "Materiais", pdest / "Materiais")
    pid = f"{neg['negocio']}/{nome}"
    dest = f"02-Projetos/{neg['negocio']}/{nome}"
    t.pendencia(f"{pid}:projeto", neg["negocio"], nome, "o CLAUDE.md do projeto (o que é, objetivo, status)", [gn("CLAUDE.md")], f"{dest}/CLAUDE.md")
    if proj["molde"] == "Oferta":
        fontes = [gn("02-Estrategia", x) for x in ("Ficha-COP.md", "Oferta.md", "Avatar.md")] + ([gn("03-Marca")] if tem_conteudo(o / "03-Marca") else [])
        t.pendencia(f"{pid}:cop", neg["negocio"], nome, "a COP do produto (a ficha antiga, a oferta, o avatar e a marca do produto viram uma ficha só)", fontes, f"{dest}/3-Estrategia/COP-{proj['base']}.md")
        t.pendencia(f"{pid}:angulos", neg["negocio"], nome, "os ângulos (a matriz de criativos antiga)", [gn("02-Estrategia", "Matriz-Criativos.md")], f"{dest}/3-Estrategia/Angulos.md")
        if tem_conteudo(o / "02-Estrategia" / "Funis"):
            t.pendencia(f"{pid}:funis", neg["negocio"], nome, "os funis (cada funil vira uma pasta, pelo molde Funil)", [gn("02-Estrategia", "Funis")], f"{dest}/3-Estrategia/Funis/")
        if any(f.suffix.lower() == ".md" for f in arquivos(o / "Pagina")):
            t.pendencia(f"{pid}:pagina", neg["negocio"], nome, "a especificação da página (vai para a pasta do funil dela; o código fica na pasta de mídia)", [gn("Pagina")], f"{dest}/3-Estrategia/Funis/<funil>/Paginas/")
    else:
        t.pendencia(f"{pid}:playbook", neg["negocio"], nome, "o playbook de conteúdo (as linhas editoriais antigas)", [gn("00-Direcao", "Linhas-Editoriais.md")], f"{dest}/3-Estrategia/Playbook-de-Conteudo.md")
        if tem_conteudo(o / "02-Pautas"):
            t.pendencia(f"{pid}:pautas", neg["negocio"], nome, "o banco de pautas", [gn("02-Pautas")], f"{dest}/3-Estrategia/Banco-de-Pautas.md")
    if tem_conteudo(o / "01-Inteligencia"):
        t.pendencia(f"{pid}:inteligencia", neg["negocio"], nome, "os estudos (dossiê, concorrentes, público, referências e transcrições viram estudos, cada um na sua pasta, e entram no Índice)",
                    [gn("01-Inteligencia")], f"{dest}/2-Inteligencia/")
    if tem_conteudo(o / "04-Entregas" / "Roteiros"):
        t.pendencia(f"{pid}:roteiros", neg["negocio"], nome, "os roteiros (cada roteiro passa a morar dentro da peça dele)", [gn("04-Entregas", "Roteiros")], f"{dest}/4-Entregas/")
    if (o / "Pagina").is_dir():
        item = {"origem": posix(o / "Pagina"), "nome": f"{neg['negocio']}-{proj['guarda']}", "de": str(t.antigo)}
        t.estado.setdefault("codigo", [])
        if item not in t.estado["codigo"]:
            t.estado["codigo"].append(item)


def trazer_negocio(t, neg):
    ndest = t.cofre / "02-Projetos" / neg["negocio"]
    ja_existia = ndest.exists()
    t.molde("Negocio", ndest, {"{{pasta-do-negocio}}": neg["negocio"], "{{Nome do negócio}}": neg["negocio"].replace("-", " ")})
    if ja_existia and not t.estado["do_molde"].get(f"02-Projetos/{neg['negocio']}/CLAUDE.md"):
        t.estado.setdefault("ja_existiam", [])
        if neg["negocio"] not in t.estado["ja_existiam"]:
            t.estado["ja_existiam"].append(neg["negocio"])
    o = neg["origem"]
    gn = lambda *x: posix(Path("02-Projetos") / neg["negocio"] / t.guarda / "_marca" / Path(*x))
    if o:
        projetos = {p["origem"].name for p in neg["projetos"]}
        for item in sorted(o.iterdir()):                              # tudo o que está na raiz da marca fica guardado, menos os projetos (têm a guarda deles)
            if item.name in projetos or item.name.startswith(".") or ORIENTACAO.match(item.name) or item.name == "Painel.base":
                continue
            if item.is_dir():
                t.copiar_arvore(item, ndest / t.guarda / "_marca" / item.name)
            else:
                t.copiar(item, ndest / t.guarda / "_marca" / item.name)
        t.copiar_arvore(o / "_Identidade" / "Logo", ndest / "Marca" / "Logo")
        d = f"02-Projetos/{neg['negocio']}"
        t.pendencia(f"{neg['negocio']}:negocio", neg["negocio"], "", "o CLAUDE.md do negócio (quem é, regras do dono, o que nunca dizer)", [gn("CLAUDE.md")], f"{d}/CLAUDE.md")
        t.pendencia(f"{neg['negocio']}:identidade", neg["negocio"], "", "a identidade (brand book, tom de voz e glossário viram um arquivo só)",
                    [gn("_Identidade", x) for x in ("Brand-Book.md", "Tom-de-Voz.md", "Glossario-e-Disclaimers.md")], f"{d}/Marca/Identidade.md")
        if tem_conteudo(o / "_Base" / "Catalogo"):
            t.pendencia(f"{neg['negocio']}:catalogo", neg["negocio"], "", "o catálogo (uma ficha por produto vira um arquivo só, com preço e escada)", [gn("_Base", "Catalogo")], f"{d}/Marca/Catalogo.md")
        t.pendencia(f"{neg['negocio']}:provas", neg["negocio"], "", "provas e objeções (história, provas e perguntas frequentes num arquivo só)",
                    [gn("_Base", x) for x in ("Historia-e-Provas.md", "FAQ-e-Objecoes.md")], f"{d}/Marca/Provas-e-Objecoes.md")
        t.pendencia(f"{neg['negocio']}:ficha-dna", neg["negocio"], "", "a Ficha-DNA (só o que o público antigo sustenta; o resto fica para a entrevista de marca)", [gn("_Base", "Publico.md")], f"{d}/Marca/Ficha-DNA.md")
        soltos = [x.name for x in o.iterdir() if x.name not in projetos and x.name not in ("_Identidade", "_Base", "CLAUDE.md", "Painel.base") and not x.name.startswith(".") and not ORIENTACAO.match(x.name)
                  and (x.is_file() or tem_conteudo(x))]
        if soltos:
            t.pendencia(f"{neg['negocio']}:soltos", neg["negocio"], "", "o que estava solto na pasta da marca (" + ", ".join(sorted(soltos)[:6]) + "): pergunte à pessoa para onde vai cada um",
                        [gn(x) for x in sorted(soltos)], f"{d}/")
    for m in neg.get("marcas_v6", []):
        t.copiar_arvore(m, ndest / t.guarda / "_marca-v6" / m.name)
        t.pendencia(f"{neg['negocio']}:marca-v6:{nome_limpo(m.name)}", neg["negocio"], "", f"a marca {m.name} da versão 6 (o que houver de identidade, provas e calendário)",
                    [posix(Path("02-Projetos") / neg["negocio"] / t.guarda / "_marca-v6" / m.name)], f"02-Projetos/{neg['negocio']}/Marca/")
    for proj in neg["projetos"]:
        trazer_projeto(t, neg, proj, ndest)
    t.gravar()


CONHECIDAS = {"00-Comece-Aqui", "00-Entrada", "01-Base", "02-Projetos", "03-Validados", "04-Mercado", "05-Midia", "06-Dados", "07-Dados", "06-Marcas", "_Sistema", "_backup"}
DA_RAIZ = {"CLAUDE.md", "Vamos iniciar.md", "Painel.base"}


def outros(antigo, soltos_em=None):
    """O que a pessoa pôs fora das pastas que o motor conhece: [(arquivo ou pasta, caminho relativo dentro de Outros)]."""
    achados = []
    try:
        for x in sorted(antigo.iterdir()):
            if x.name.startswith(".") or ORIENTACAO.match(x.name) or x.name in CONHECIDAS or x.name in DA_RAIZ or x.name.endswith("-Midia"):
                continue
            achados.append((x, Path("raiz") / x.name))
    except OSError:
        pass
    raiz = antigo / "02-Projetos"
    if raiz.is_dir():
        reconhecidos = {n["origem"].name for n in mapa(antigo, soltos_em) if n["origem"]} | {p["origem"].name for n in mapa(antigo, soltos_em) for p in n["projetos"] if p["origem"].parent == raiz}
        for x in sorted(raiz.iterdir()):
            if x.name.startswith((".", "_")) or x.name.startswith("Exemplo-") or ORIENTACAO.match(x.name) or x.name in DA_RAIZ or x.name in reconhecidos:
                continue
            achados.append((x, Path("02-Projetos") / x.name))
    for d in ("06-Dados", "07-Dados"):
        if (antigo / d).is_dir():
            for x in sorted((antigo / d).iterdir()):
                if x.name.startswith(".") or ORIENTACAO.match(x.name) or x.name in ("Relatorios", "Metricas", "Insights"):
                    continue
                achados.append((x, Path(d) / x.name))
    return [(x, r) for x, r in achados if x.is_file() or tem_conteudo(x)]


def trazer_outros(t, soltos_em):
    n = 0
    for x, r in outros(t.antigo, soltos_em):
        destino = t.dir / t.velho / "Outros" / r
        n += t.copiar_arvore(x, destino) if x.is_dir() else bool(t.copiar(x, destino))
    if n or (t.dir / t.velho / "Outros").exists():
        t.estado["outros"] = max(n, t.estado.get("outros", 0))
        t.pendencia("raiz:outros", "", "", "o que estava fora das pastas conhecidas do cofre antigo (anotações soltas, pastas de cliente fora de marca): pergunte à pessoa o que é cada um e leve ao lugar certo",
                    [f"06-Dados/Migracao/{t.velho}/Outros"], "o lugar que a pessoa disser (um projeto, 03-Validados ou 00-Entrada)")


def trazer_raiz(t):
    a, c = t.antigo, t.cofre
    t.copiar_arvore(a / "00-Entrada", c / "00-Entrada")
    t.copiar_arvore(a / "03-Validados", c / "03-Validados")
    for sub in ("Skills", "Radar-GitHub"):
        t.copiar_arvore(a / "04-Mercado" / sub, c / "03-Validados" / "Skills")
    if any(True for f in arquivos(a / "04-Mercado") if f.relative_to(a / "04-Mercado").parts[0] not in ("Skills", "Radar-GitHub")):
        t.copiar_arvore(a / "04-Mercado", t.dir / t.velho / "Mercado", menos=("Skills", "Radar-GitHub"))
        t.pendencia("raiz:mercado", "", "", "os estudos de mercado (cada um vira um estudo na pasta da categoria dele, com o Dossiê e o material bruto, e entra no Índice)",
                    [f"06-Dados/Migracao/{t.velho}/Mercado"], "04-Mercado/")
    dados = next((a / d for d in ("06-Dados", "07-Dados") if (a / d).is_dir()), None)
    if dados:
        t.copiar_arvore(dados / "Relatorios", c / "06-Dados" / "Relatorios")
        for sub in ("Metricas", "Insights"):
            t.copiar_arvore(dados / sub, t.dir / t.velho / sub)
        t.pendencia("raiz:dados", "", "", "as fontes de dados e os insights (as pastas antigas viram dois arquivos)",
                    [f"06-Dados/Migracao/{t.velho}/Metricas", f"06-Dados/Migracao/{t.velho}/Insights"], "06-Dados/Fontes-de-Dados.md e 06-Dados/Insights.md")
    if (a / "_Sistema" / "Erros-Corrigidos.md").is_file():
        t.copiar(a / "_Sistema" / "Erros-Corrigidos.md", t.dir / t.velho / "Erros-Corrigidos.md")
        t.pendencia("raiz:erros", "", "", "os erros já corrigidos (acrescentar ao arquivo do cofre novo, no formato dele, só o que ainda vale)",
                    [f"06-Dados/Migracao/{t.velho}/Erros-Corrigidos.md"], "_Sistema/Erros-Corrigidos.md")
    if tem_conteudo(a / "01-Base" / "Cardapio"):
        t.copiar_arvore(a / "01-Base" / "Cardapio", t.dir / t.velho / "Cardapio")
        t.pendencia("raiz:cardapio", "", "", "o cardápio (o que a pessoa tinha mudado no dela)", [f"06-Dados/Migracao/{t.velho}/Cardapio"], "01-Base/Cardapio/")
    for sub, campo_ in (("skills", "skills"), ("agents", "agentes")):
        for item in do_aluno(a, c, sub):
            if item.is_dir():
                t.copiar_arvore(item, c / ".claude" / sub / item.name)
            else:
                t.copiar(item, c / ".claude" / sub / item.name)
            t.estado.setdefault(campo_, [])
            if item.name not in t.estado[campo_]:
                t.estado[campo_].append(item.name)
    t.gravar()


def copiar_sem_trocar(origem, destino):
    """Copia uma pasta para dentro de outra sem nunca trocar um arquivo que já está lá: nome ocupado por outro conteúdo, o novo entra com número."""
    origem, destino = Path(origem), Path(destino)
    for raiz, pastas, nomes in os.walk(origem):
        pastas[:] = sorted(d for d in pastas if d not in PULAR_PASTA and not d.startswith(".next"))
        for n in sorted(nomes):
            f = Path(raiz) / n
            alvo, k = destino / f.relative_to(origem), 1
            while alvo.exists():
                a, b = alvo.stat(), f.stat()
                if a.st_size == b.st_size and (int(a.st_mtime) == int(b.st_mtime) or hashlib.sha256(alvo.read_bytes()).digest() == hashlib.sha256(f.read_bytes()).digest()):
                    break                                              # é o mesmo arquivo, já veio
                k += 1
                alvo = alvo.with_name(f"{Path(n).stem}-{k}{Path(n).suffix}")
            else:
                alvo.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, alvo)


def trazer_midia(t, copiar):
    velha, nova = pasta_de_midia(t.antigo), pasta_de_midia(t.cofre)
    todas = {k: v for k, v in (t.estado.get("midia") or {}).items() if isinstance(v, dict) and "pastas" in v}
    info = dict(todas.get(str(t.antigo)) or {})                       # o que vale é o desta pasta antiga, não o de outra já trazida
    codigos = [c for c in t.estado.get("codigo", []) if c.get("de") == str(t.antigo)]
    info.update({"antiga": posix(velha) if velha else "", "nova": posix(nova) if nova else "", "pastas": {}, "codigo": len(codigos)})
    info.setdefault("copiada", False)
    info.pop("recusa", None)
    fontes = {}                                                       # nome mostrado → pasta de origem
    for base, prefixo in ((velha, ""), (t.antigo / "05-Midia", "dentro-do-cofre/")):
        if base and base.is_dir() and not (base == velha and prefixo):
            for sub in ("Brutos", "Exports", "Gerados", "Anexos", "codigo", "coletas"):
                if (base / sub).is_dir() and tem_conteudo(base / sub) and not any(mesma_pasta(base / sub, f) for f in fontes.values()):
                    fontes[prefixo + sub] = base / sub
    for nome, pasta in fontes.items():
        info["pastas"][nome] = tamanho(pasta)
    if copiar and not t.simular:
        if not nova:
            info["recusa"] = "não achei a pasta de mídia deste cofre (linha midia_dir do _Sistema/config.md)"
        else:
            precisa = sum(info["pastas"].values()) + sum(tamanho(c["origem"]) for c in codigos)
            try:
                nova.mkdir(parents=True, exist_ok=True)
                livre = shutil.disk_usage(nova).free
                if precisa * 1.1 + 200 * 1024 * 1024 > livre:
                    info["recusa"] = f"não há espaço: a mídia ocupa {legivel(precisa)} e o disco tem {legivel(livre)} livres"
                else:
                    for nome, pasta in fontes.items():
                        copiar_sem_trocar(pasta, nova / "_Arquivo" / t.velho / nome)
                    for cod in codigos:
                        copiar_sem_trocar(cod["origem"], nova / "_Sistema" / "codigo" / (cod["nome"] + t.suf))
                    info["copiada"] = True
            except (OSError, shutil.Error) as e:
                info["recusa"] = f"a cópia da mídia parou no meio ({getattr(e, 'strerror', None) or type(e).__name__}); o que já veio fica, e pode rodar de novo"
    todas[str(t.antigo)] = info
    t.estado["midia"] = todas
    return info


# ───────────────────────── comandos ─────────────────────────

def cmd_achar(a):
    achados = antigos()
    if not achados:
        print("ANTIGO: nenhum (se a pasta existe em outro lugar, passe o caminho em --antigo)")
        return 0
    for c in achados:
        print(f"ANTIGO: {posix(c)} · versão {versao_antiga(c) or 'não anotada'}")
    return 0


def cmd_inventario(a):
    cofre = achar_cofre(a.cofre)
    antigo = pasta_antiga(a.antigo, cofre)
    negs = mapa(antigo, a.soltos_em)
    print(f"INVENTÁRIO · {posix(antigo)} · versão {versao_antiga(antigo) or 'não anotada'}")
    for n in negs:
        print(f"  negócio {n['negocio']}" + ("" if n["origem"] else "  (nome proposto: os projetos estavam soltos, sem marca; troque com --soltos-em)"))
        for p in n["projetos"]:
            print(f"    projeto {p['nome']} ({'conteúdo' if p['molde'] == 'Conteudo' else 'oferta'}) · {sum(1 for _ in arquivos(p['origem']))} arquivos")
    if not negs:
        print("  nenhum negócio nem projeto da pessoa em 02-Projetos")
    for rot, sub in (("validados", "03-Validados"), ("mercado", "04-Mercado"), ("entrada", "00-Entrada")):
        print(f"  {rot}: {sum(1 for _ in arquivos(antigo / sub))} arquivos")
    fora = outros(antigo, a.soltos_em)
    if fora:
        print(f"  fora das pastas conhecidas: {len(fora)} item(ns) (vêm para a guarda e eu pergunto para onde vai cada um)")
    sk = do_aluno(antigo, cofre, "skills")
    print(f"  skills criadas pela pessoa: {len(sk)}" + (" (" + ", ".join(s.name for s in sk) + ")" if sk else ""))
    ag = do_aluno(antigo, cofre, "agents")
    if ag:
        print(f"  agentes criados pela pessoa: {len(ag)} (" + ", ".join(x.stem for x in ag) + ")")
    m = pasta_de_midia(antigo)
    if m and m.is_dir():
        partes = {s: tamanho(m / s) for s in ("Brutos", "Exports", "Gerados", "Anexos", "codigo", "coletas") if (m / s).is_dir()}
        print(f"  pasta de mídia: {posix(m)} · do trabalho da pessoa: {legivel(sum(partes.values()))}" + (" (" + ", ".join(f"{k} {legivel(v)}" for k, v in partes.items()) + ")" if partes else ""))
    else:
        print("  pasta de mídia: não encontrada")
    return 0


def cmd_trazer(a):
    cofre = achar_cofre(a.cofre)
    antigo = pasta_antiga(a.antigo, cofre)
    t = Trabalho(cofre, antigo, a.simular)
    antigo = t.antigo
    comecou = time.time()                                             # antes de ler a pasta antiga: o que mudar lá durante a cópia conta como "depois"
    lembrado = t.estado.setdefault("soltos_em", {})
    if a.soltos_em:
        lembrado[str(antigo)] = a.soltos_em
    else:
        a.soltos_em = lembrado.get(str(antigo))                       # rodar de novo sem a opção não cria um segundo negócio
    negs = mapa(antigo, a.soltos_em)
    midia = {"pastas": {}, "copiada": False}
    try:
        t.estado["origem"], t.estado["versao_antiga"], t.estado["trazido_em"] = str(antigo), versao_antiga(antigo), HOJE
        t.estado.setdefault("orientacao_sem_marca", {})[str(antigo)] = orientacao_da_pessoa(antigo)
        t.estado.setdefault("versoes", {})[str(antigo)] = versao_antiga(antigo) or "não anotada"
        for n in negs:
            trazer_negocio(t, n)
        trazer_raiz(t)
        trazer_outros(t, a.soltos_em)
        t.gravar()
        midia = trazer_midia(t, a.midia == "copiar")
    finally:                                                          # se parar no meio, o que já veio fica anotado: rodar de novo continua de onde parou
        ja = {x["negocio"]: x for x in t.estado.get("negocios", [])}
        for n in negs:
            ja.setdefault(n["negocio"], {"negocio": n["negocio"], "projetos": []})
            ja[n["negocio"]]["projetos"] = sorted(set(ja[n["negocio"]]["projetos"]) | {p["nome"] for p in n["projetos"]})
        t.estado["negocios"] = list(ja.values())
        t.estado["conflitos"] = sorted(set(t.estado.get("conflitos", [])) | set(t.conflitos))
        t.estado["pesados"] = sorted(set(t.estado.get("pesados", [])) | set(t.pesados))
        t.estado["erros"], t.estado["sem_gravar"] = sorted(set(t.erros)), sorted(set(t.sem_gravar))
        if not isinstance(t.estado.get("trazido_ts"), dict):
            t.estado["trazido_ts"] = {}
        t.estado["trazido_ts"][str(antigo)] = comecou
        t.estado["reclassificar"] = sorted(set(t.estado.get("reclassificar", [])) | set(t.reclassificadas))
        t.gravar()
    abertas = [p for p in t.estado["pendencias"] if not p["feito"]]
    print(("SIMULAÇÃO (nada foi gravado)" if a.simular else "TRAZIDO") + f" · de {posix(antigo)}")
    print(f"  negócios: {len(negs)} · projetos: {sum(len(n['projetos']) for n in negs)} · arquivos copiados: {t.novos} · já estavam aqui: {t.iguais}")
    print("  para converter com a pessoa: " + ("a lista sai depois de trazer de verdade" if a.simular else f"{len(abertas)} (veja `pendencias`)"))
    for nome in t.estado.get("ja_existiam", []):
        print(f"  o negócio {nome} JÁ EXISTIA neste cofre: nada dele foi trocado; o que veio da pasta antiga entrou ao lado e na guarda. Na conversão, acrescente ao que a pessoa já tem, sem substituir")
    if t.conflitos:
        print(f"  não troquei {len(set(t.conflitos))} arquivo(s) que a pessoa já mudou neste cofre (lista em 06-Dados/Migracao/estado.json, campo conflitos)")
    if t.renomeados:
        print(f"  {len(t.renomeados)} arquivo(s) entraram com um número no nome, porque outro arquivo já ocupava o lugar (a lista inteira está em estado.json, campo renomeados): " + ", ".join(t.renomeados[:5]) + (" ..." if len(t.renomeados) > 5 else ""))
    if t.pesados:
        print(f"  ficaram na pasta antiga {len(set(t.pesados))} arquivo(s) pesado(s) (vídeo, áudio, pacote ou imagem grande): o lugar deles é a pasta de mídia (lista em estado.json, campo pesados)")
    if t.erros:
        print(f"  NÃO consegui ler {len(set(t.erros))} arquivo(s) da pasta antiga (lista em estado.json, campo erros): o resto veio; rode de novo depois de ver o que há com eles")
    if t.sem_gravar:
        print(f"  NÃO consegui gravar {len(set(t.sem_gravar))} arquivo(s) NESTE cofre (lista em estado.json, campo sem_gravar): veja a permissão ou o espaço da pasta e rode de novo")
    por_ver = leia_me_por_ver(t.estado)
    if por_ver:
        print(f"  {len(por_ver)} arquivo(s) chamado(s) _LEIA-ME parecem ser da pessoa, não do produto, e NÃO vieram (veja `conferir`): leia cada um na pasta antiga e, se for dela, copie com outro nome para o lugar certo; depois rode `feito leia-me`")
    if t.reclassificadas:
        print(f"  {len(t.reclassificadas)} peça(s) trazida(s) por uma versão anterior do motor ficaram onde estavam, mas pelo tipo deveriam estar em outra pasta (lista em estado.json, campo reclassificar): mostre à pessoa e, com o ok, mova")
    if t.suf:
        print(f"  esta é a {t.suf[1:]}ª pasta antiga trazida para este cofre: os originais dela ficam em _Arquivo/{t.velho}/ e as pendências dela terminam em {t.idsuf}")
    if midia.get("pastas") or midia.get("codigo"):
        tam = legivel(sum(midia["pastas"].values()))
        if midia.get("recusa"):
            print(f"  mídia NÃO copiada: {midia['recusa']}")
        elif midia.get("copiada"):
            print(f"  mídia do trabalho da pessoa ({tam}): copiada para _Arquivo/{t.velho} da pasta de mídia nova; o código de página, para _Sistema/codigo de lá. Nenhum arquivo que já estava lá foi trocado")
        else:
            print(f"  mídia do trabalho da pessoa: {tam} em {midia['antiga']}" + (f" · e o código de {midia['codigo']} página(s)" if midia.get("codigo") else "") + " · NÃO copiados (rode de novo com --midia copiar, se a pessoa quiser e houver espaço)")
    for rot, campo_ in (("skills", "skills"), ("agentes", "agentes")):
        if t.estado.get(campo_):
            print(f"  {rot} da pessoa trazidos: " + ", ".join(t.estado[campo_]))
    print("  a pasta antiga não foi alterada")
    return 0


def cmd_pendencias(a):
    cofre = achar_cofre(a.cofre)
    est = ler_json(cofre / "06-Dados" / "Migracao" / "estado.json")
    if not est:
        print("PENDÊNCIAS: nada foi trazido ainda (rode `trazer`)")
        return 1
    abertas = [p for p in est["pendencias"] if not p["feito"]]
    print(f"PENDÊNCIAS: {len(abertas)} abertas de {len(est['pendencias'])}")
    for p in abertas:
        onde = p["negocio"] + (f" › {p['projeto']}" if p["projeto"] else "") if p["negocio"] else "cofre"
        print(f"- {p['id']}\n    onde: {onde}\n    o que: {p['o_que']}\n    ler: " + " · ".join(p["fontes"]) + f"\n    gravar em: {p['destino']}")
    return 0


def cmd_feito(a):
    cofre = achar_cofre(a.cofre)
    arq = cofre / "06-Dados" / "Migracao" / "estado.json"
    est = ler_json(arq) or {}
    if a.id == "leia-me":
        est["orientacao_vista"] = sorted(set(est.get("orientacao_vista", [])) | set(leia_me_por_ver(est)))
        arq.write_text(json.dumps(est, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("FEITO: leia-me")
        return 0
    for p in est.get("pendencias", []):
        if p["id"] == a.id:
            p["feito"], p["feito_em"] = True, HOJE
            arq.write_text(json.dumps(est, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"FEITO: {a.id}")
            return 0
    print(f"NÃO ACHEI a pendência {a.id}")
    return 1


def cmd_conferir(a):
    cofre = achar_cofre(a.cofre)
    est = ler_json(cofre / "06-Dados" / "Migracao" / "estado.json")
    if not est:
        print("CONFERÊNCIA: nada foi trazido ainda")
        return 1
    faltas = []
    for n in est.get("negocios", []):
        base = cofre / "02-Projetos" / n["negocio"]
        if not (base / "CLAUDE.md").is_file():
            faltas.append(f"o negócio {n['negocio']} não está no cofre novo")
            continue
        for f in base.rglob("*"):
            if GUARDA in posix(f):
                continue
            if "{{" in f.name:
                faltas.append(f"nome por preencher: {posix(f.relative_to(cofre))}")
            elif f.is_file() and f.suffix in (".md", ".base") and re.search(r"\{\{pasta-do-|\{\{Nome do (negócio|projeto)\}\}", f.read_text(encoding="utf-8", errors="replace")):
                faltas.append(f"campo de nome por preencher em {posix(f.relative_to(cofre))}")
        for p in n["projetos"]:
            if not (base / p / "CLAUDE.md").is_file():
                faltas.append(f"o projeto {n['negocio']}/{p} não está no cofre novo")
    vazou = [posix(f.relative_to(cofre)) for f in (cofre / "02-Projetos").rglob("*.md") if f.is_file() and LICENCA.search(f.read_text(encoding="utf-8", errors="replace")) and "Exemplo-" not in posix(f)]
    abertas = [p for p in est["pendencias"] if not p["feito"]]
    print(f"CONFERÊNCIA · trazido de {posix(est['origem'])} em {est.get('trazido_em', '?')}")
    print(f"  negócios: {len(est.get('negocios', []))} · projetos: {sum(len(n['projetos']) for n in est.get('negocios', []))} · arquivos: {len(est['copiados'])}")
    print(f"  conversões feitas: {len(est['pendencias']) - len(abertas)} de {len(est['pendencias'])}")
    for f in faltas:
        print(f"  falta  {f}")
    for v in vazou:
        print(f"  falta  linha da licença antiga em {v}")
    for p in abertas:
        print(f"  aberta {p['id']}: {p['o_que']}")
    for c in est.get("conflitos", []):
        print(f"  aviso  não troquei (a pessoa já mudou aqui): {c}")
    for e in est.get("erros", []):
        print(f"  aviso  não consegui ler na pasta antiga: {e}")
    for e in est.get("sem_gravar", []):
        print(f"  aviso  não consegui gravar neste cofre: {e}")
    for e in leia_me_por_ver(est):
        print(f"  aviso  _LEIA-ME que parece ser da pessoa ficou na pasta antiga: {e} (depois de ver todos, rode `feito leia-me`)")
    for e in est.get("reclassificar", []):
        if not (cofre / e.split(" → ")[0]).is_file():
            continue                                                  # a peça já saiu de lá: resolvido
        print(f"  aviso  peça que pelo tipo deveria estar em outra pasta: {e}")
    for origem, n in mudou_depois(est).items():
        print(f"  aviso  {n} arquivo(s) mudaram na PASTA ANTIGA depois de trazer ({posix(origem)}): ela continua recebendo trabalho (Orquestrador antigo ligado, tarefa agendada ou conversa aberta nela). Para buscar o que é novo: `{de_novo(est, origem)}`; e veja o passo 6 da skill")
    print("RESULTADO: " + ("TUDO TRAZIDO E CONVERTIDO" if not (faltas or vazou or abertas) else f"FALTAM {len(faltas) + len(vazou)} ITENS · {len(abertas)} conversões abertas"))
    return 0 if not (faltas or vazou) else 1


def so_o_motivo(msg):
    """Das mensagens guardadas ("<caminho>: <motivo>"), só o motivo: o caminho pode trazer nome de negócio, de cliente ou de arquivo."""
    return str(msg).rsplit(": ", 1)[-1][:120]


def cmd_relatorio(a):
    import platform
    cofre = achar_cofre(a.cofre)
    est = ler_json(cofre / "06-Dados" / "Migracao" / "estado.json")
    man = ler_json(cofre / "_Sistema" / "manifesto.json") or {}
    if not est:                                                       # instalação nova, sem nada trazido: relatório curto, só para mostrar e enviar
        print("\n".join(["# Relatório da instalação · BLACK UNLEASHED", "",
                         "> RELATÓRIO, não é pedido de ajuda. Só números e versões: sem nome nem conteúdo.", "",
                         "## Computador e versões",
                         f"- sistema: {platform.system()} {platform.release()} · Python {platform.python_version()}",
                         f"- versão instalada agora: {man.get('versao', '?')}",
                         f"- veio de uma versão antiga: {'há pasta antiga neste computador, nada trazido ainda' if antigos() else 'não'}", "",
                         "## O que a pessoa achou (o Claude pergunta e escreve aqui, com as palavras dela)",
                         "- o que funcionou bem:", "- onde travou ou ficou confuso:", "- algo que faltou:", "- quanto tempo levou, mais ou menos:", ""]))
        print("RELATÓRIO: de instalação (nada foi trazido de versão antiga); não gravei arquivo")
        return 0
    pend = est.get("pendencias", [])
    por_tipo = {}
    for p in pend:
        tipo = re.sub(r"@\d+$", "", p["id"]).split(":")[1] if ":" in p["id"] else "?"
        por_tipo.setdefault(tipo, [0, 0])
        por_tipo[tipo][0] += 1
        por_tipo[tipo][1] += bool(p.get("feito"))
    ext = {}
    for chave in est.get("copiados", {}):
        e = Path(chave).suffix.lower() or "(sem extensão)"
        ext[e] = ext.get(e, 0) + 1
    midias = [m for m in (est.get("midia") or {}).values() if isinstance(m, dict)]
    orq = []
    for rot, pth in (("pasta do Orquestrador antigo", Path.home() / ".orquestrador"), ("painel antigo instalado", Path.home() / ".paperclip")):
        if pth.exists():
            orq.append(rot)
    L = ["# Relatório da migração · BLACK UNLEASHED", "",
         "> RELATÓRIO, não é pedido de ajuda. Só números e o motivo dos erros: sem caminho, sem nome de negócio, de projeto ou de arquivo, e sem conteúdo.", "",
         "## Computador e versões",
         f"- sistema: {platform.system()} {platform.release()} · Python {platform.python_version()}",
         f"- versão instalada agora: {man.get('versao', '?')}",
         f"- versão antiga: {', '.join(sorted(set((est.get('versoes') or {}).values()) or {est.get('versao_antiga') or 'não anotada'}))} · pastas antigas trazidas: {len(est.get('guardas') or {}) or 1}",
         f"- trazido em: {est.get('trazido_em', '?')} · relatório de {HOJE}", "",
         "## O que veio",
         f"- negócios: {len(est.get('negocios', []))} · projetos: {sum(len(n['projetos']) for n in est.get('negocios', []))}",
         f"- arquivos copiados: {len(est.get('copiados', {}))} (" + ", ".join(f"{k} {v}" for k, v in sorted(ext.items(), key=lambda x: -x[1])[:8]) + ")",
         f"- negócios que já existiam neste cofre: {len(est.get('ja_existiam', []))}",
         f"- skills da pessoa: {len(est.get('skills', []))} · agentes da pessoa: {len(est.get('agentes', []))}",
         f"- arquivos fora das pastas conhecidas (vieram para a guarda, com pendência): {est.get('outros', 0)}", "",
         "## Avisos do motor",
         f"- arquivos que entraram com número no nome: {len(est.get('renomeados', []))}",
         f"- arquivos que a pessoa mudou aqui e não foram trocados: {len(est.get('conflitos', []))}",
         f"- arquivos pesados que ficaram na pasta antiga: {len(est.get('pesados', []))}",
         f"- arquivos que não consegui ler na pasta antiga: {len(est.get('erros', []))}",
         f"- arquivos que não consegui gravar neste cofre: {len(est.get('sem_gravar', []))}"]
    for campo_, rot in (("erros", "ao ler"), ("sem_gravar", "ao gravar")):
        motivos = {}
        for e in est.get(campo_, []):
            motivos[so_o_motivo(e)] = motivos.get(so_o_motivo(e), 0) + 1
        for m, n in sorted(motivos.items(), key=lambda x: -x[1])[:8]:
            L.append(f"  - {rot}: {m} ({n})")
    L += ["", "## Conversões (o que o Claude converte com a pessoa)",
          f"- feitas: {sum(bool(p.get('feito')) for p in pend)} de {len(pend)}"]
    L += [f"  - {t}: {f} de {n}" for t, (n, f) in sorted(por_tipo.items())]
    L += ["", "## Mídia"]
    if not midias:
        L.append("- sem pasta de mídia antiga encontrada")
    for m in midias:
        L.append(f"- tamanho do trabalho da pessoa: {legivel(sum((m.get('pastas') or {}).values()))} · páginas com código: {m.get('codigo', 0)} · copiada: {'sim' if m.get('copiada') else 'não'}" + (f" · motivo: {m['recusa']}" if m.get("recusa") else ""))
    L += ["", "## Orquestrador antigo", "- " + (", ".join(orq) if orq else "nenhum sinal"), "",
          "## O que a pessoa achou (o Claude pergunta e escreve aqui, com as palavras dela)",
          "- o que funcionou bem:", "- onde travou ou ficou confuso:", "- algo que faltou vir:", "- quanto tempo levou, mais ou menos:", ""]
    texto = "\n".join(L)
    destino = cofre / "06-Dados" / "Migracao" / "Relatorio-da-migracao.md"
    destino.write_text(texto, encoding="utf-8")
    print(texto)
    print(f"RELATÓRIO: gravado em {posix(destino.relative_to(cofre))}")
    return 0


def cmd_orquestrador(a):
    sinais = []
    for rot, p in (("pasta ~/.orquestrador", Path.home() / ".orquestrador"), ("painel instalado em ~/.paperclip", Path.home() / ".paperclip")):
        if p.exists():
            sinais.append(rot)
    try:
        with socket.create_connection(("127.0.0.1", int(os.environ.get("BLACK_UNLEASHED_PORTA_ANTIGA") or 3200)), timeout=1.5):
            sinais.append("painel respondendo na porta 3200 (está ligado agora)")
    except (OSError, ValueError):
        pass
    for c in antigos():
        if (c / "_Sistema" / "Fabrica" / "Mandato-Maestro.md").is_file():
            sinais.append(f"peças do Orquestrador antigo em {posix(c)}")
    try:
        est = ler_json(achar_cofre(getattr(a, "cofre", None)) / "06-Dados" / "Migracao" / "estado.json") or {}
    except SystemExit:
        est = {}
    depois = sum(mudou_depois(est).values()) if est else 0
    if not sinais:
        print("ORQUESTRADOR ANTIGO: nenhum sinal")
        if depois:
            print(f"  mas {depois} arquivo(s) mudaram na pasta antiga depois de trazer: veja se há tarefa agendada ou conversa aberta nela")
        return 0
    print("ORQUESTRADOR ANTIGO: " + ("LIGADO" if any("porta 3200" in s for s in sinais) else "instalado, desligado agora"))
    for s in sinais:
        print(f"  {s}")
    if depois:
        print(f"  TRABALHO NOVO NA PASTA ANTIGA: {depois} arquivo(s) mudaram lá depois de trazer. Diga à pessoa; o `conferir` mostra o comando para buscar")
    return 0


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Trazer o trabalho de um BLACK UNLEASHED antigo para a versão 10")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("achar")
    sub.add_parser("orquestrador")
    for nome in ("inventario", "trazer", "pendencias", "feito", "conferir", "relatorio"):
        p = sub.add_parser(nome)
        p.add_argument("--cofre", default=".")
        if nome in ("inventario", "trazer"):
            p.add_argument("--antigo", default="")
            p.add_argument("--soltos-em", default="")
        if nome == "trazer":
            p.add_argument("--simular", action="store_true")
            p.add_argument("--midia", choices=("copiar", "nao"), default="nao")
        if nome == "feito":
            p.add_argument("id")
    a = ap.parse_args()
    sys.exit({"achar": cmd_achar, "inventario": cmd_inventario, "trazer": cmd_trazer, "pendencias": cmd_pendencias, "feito": cmd_feito,
              "conferir": cmd_conferir, "orquestrador": cmd_orquestrador, "relatorio": cmd_relatorio}[a.cmd](a))


if __name__ == "__main__":
    main()

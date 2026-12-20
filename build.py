# Gerador do modelo de site de clinica odontologica da Nuvflow (demo ficticia)
import os, json, urllib.parse, shutil, datetime

OUT = "site"
CLINICA = "Lumen Odontologia"
CIDADE = "Brasília"
CIDADE_SLUG = "brasilia"
BAIRRO = "Asa Norte"
BAIRRO_SLUG = "asa-norte"
WA = "5561900000000"  # [confirmar] numero real da clinica
TEL = "(61) 90000-0000 [confirmar]"
ENDERECO = "SCLN 000, Bloco X, Sala 000 – Asa Norte, Brasília/DF [confirmar]"
HORARIO = "Seg a sex, 8h às 19h · Sáb, 8h às 12h [confirmar]"
RT = "Dra. Helena Duarte · CRO-DF 00000 [confirmar]"
CNPJ = "00.000.000/0001-00 [confirmar]"
REVISAO = "18/12/2026"

def wa(msg):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg)

EQUIPE = [
    dict(foto="helena", slug="helena-duarte", nome="Dra. Helena Duarte", esp="Implantodontia e reabilitação oral", cro="CRO-DF 00000", ini="HD",
         form=["Graduação em Odontologia [confirmar]", "Especialização em Implantodontia [confirmar]", "Responsável técnica da clínica"],
         trat=["implante-dentario", "protese-dentaria", "reabilitacao-oral"]),
    dict(foto="rafael", slug="rafael-campos", nome="Dr. Rafael Campos", esp="Ortodontia e alinhadores", cro="CRO-DF 00000", ini="RC",
         form=["Graduação em Odontologia [confirmar]", "Especialização em Ortodontia [confirmar]"],
         trat=["aparelho-ortodontico", "alinhadores-invisiveis"]),
    dict(foto="marina", slug="marina-lopes", nome="Dra. Marina Lopes", esp="Endodontia e clínica geral", cro="CRO-DF 00000", ini="ML",
         form=["Graduação em Odontologia [confirmar]", "Especialização em Endodontia [confirmar]"],
         trat=["tratamento-de-canal", "clinico-geral", "limpeza-dental"]),
    dict(foto="bruno", slug="bruno-sa", nome="Dr. Bruno Sá", esp="Estética e periodontia", cro="CRO-DF 00000", ini="BS",
         form=["Graduação em Odontologia [confirmar]", "Especialização em Periodontia [confirmar]"],
         trat=["clareamento-dental", "facetas-dentais", "periodontia"]),
]
EQ = {e["slug"]: e for e in EQUIPE}

# Tratamentos: slug, nome, resumo, perguntas (q, a), tabela (cabecalho, linhas), responsaveis
T = [
 ("clinico-geral", "Clínico geral", "Consulta de rotina, diagnóstico e plano para o que precisar.",
  [("Quando passar no clínico geral?", "Uma vez por ano, ou antes se houver dor, sangramento ou sensibilidade. É a porta de entrada para qualquer outro tratamento."),
   ("O que acontece na primeira consulta?", "Conversa, exame clínico, fotos e, se necessário, pedido de radiografia. Você sai com um plano por escrito."),
   ("Preciso de radiografia?", "Só quando o exame clínico não basta. O dentista explica o motivo antes de pedir."),
   ("Vocês resolvem tudo no mesmo lugar?", "Sim. Se precisar de especialista, ele atende aqui mesmo, com o seu histórico em mãos.")],
  (["", "Consulta de rotina", "Consulta com dor"], [["Objetivo", "Prevenir e revisar", "Aliviar e diagnosticar"], ["Duração média", "40 min [confirmar]", "30 a 60 min [confirmar]"], ["Saída", "Plano de cuidados", "Alívio e próximo passo"]]),
  ["marina-lopes"]),
 ("implante-dentario", "Implante dentário", "Repõe dente perdido com base fixa no osso.",
  [("Quem pode fazer implante?", "A maioria dos adultos com osso suficiente e saúde controlada. A avaliação com tomografia confirma."),
   ("Dói?", "O procedimento é feito com anestesia local. O pós costuma ser tranquilo, com orientação e medicação prescrita."),
   ("Quanto tempo leva?", "Depende do caso. Em geral, alguns meses entre a instalação e a coroa definitiva, com etapas explicadas no plano."),
   ("E se eu não tiver osso suficiente?", "Existem técnicas de enxerto. O especialista diz se é o seu caso na avaliação.")],
  (["", "Implante", "Ponte fixa", "Prótese removível"], [["Desgasta dentes vizinhos", "Não", "Sim", "Não"], ["Fixo", "Sim", "Sim", "Não"], ["Preserva o osso", "Sim", "Parcial", "Não"]]),
  ["helena-duarte"]),
 ("protese-dentaria", "Prótese dentária", "Coroas, pontes e próteses para devolver função e estética.",
  [("Qual prótese é melhor?", "Depende de quantos dentes faltam, do osso e do seu objetivo. O plano compara as opções."),
   ("Prótese fixa ou removível?", "A fixa dá mais conforto e firmeza. A removível é mais simples e pode ser o primeiro passo."),
   ("Quanto dura uma prótese?", "Muitos anos, com higiene e revisão periódica."),
   ("Dá para fazer sobre implante?", "Sim. É uma das formas mais estáveis de reabilitar.")],
  (["", "Coroa", "Ponte", "Protocolo"], [["Indicação", "1 dente", "2 a 4 dentes", "Arcada inteira"], ["Fixação", "Dente ou implante", "Dentes ou implantes", "Implantes"]]),
  ["helena-duarte"]),
 ("reabilitacao-oral", "Reabilitação oral", "Plano completo quando vários dentes precisam de cuidado.",
  [("O que é reabilitação oral?", "Um plano que junta especialidades para recuperar mastigação, conforto e estética."),
   ("Quanto tempo leva?", "Varia muito. O plano mostra cada etapa com prazo estimado."),
   ("Posso fazer por etapas?", "Sim. Organizamos por prioridade de saúde e pelo seu orçamento."),
   ("Quem coordena o tratamento?", "Uma especialista responsável acompanha do início ao fim.")],
  (["", "Por etapas", "Concentrado"], [["Ritmo", "Mais leve", "Mais rápido"], ["Investimento", "Diluído", "Concentrado"]]),
  ["helena-duarte"]),
 ("clareamento-dental", "Clareamento dental", "Dentes mais claros com acompanhamento profissional.",
  [("Clareamento estraga o dente?", "Feito com orientação profissional, não. Pode haver sensibilidade passageira, que o dentista controla."),
   ("Caseiro ou no consultório?", "O caseiro é gradual. O de consultório é mais rápido. Muitas vezes combinamos os dois."),
   ("Quanto tempo dura?", "Depende dos hábitos. Café, vinho e cigarro reduzem a duração."),
   ("Clareia restauração e faceta?", "Não. Por isso a avaliação vem antes.")],
  (["", "Caseiro", "Consultório"], [["Velocidade", "Gradual", "Rápida"], ["Sessões", "Uso diário em casa", "1 a 3 [confirmar]"], ["Acompanhamento", "Retornos", "Na cadeira"]]),
  ["bruno-sa"]),
 ("facetas-dentais", "Facetas dentais", "Ajuste de cor, forma e tamanho dos dentes.",
  [("Faceta ou lente de contato?", "A lente é mais fina. A escolha depende do dente e do resultado desejado."),
   ("Precisa desgastar?", "Às vezes, pouco. Em alguns casos, nada. A avaliação define."),
   ("Fica natural?", "O planejamento é feito com fotos e prova antes da peça final."),
   ("Quanto dura?", "Muitos anos, com cuidado e revisão.")],
  (["", "Resina", "Porcelana"], [["Sessões", "Menos", "Mais"], ["Durabilidade", "Boa", "Maior"], ["Reparo", "Simples", "Troca da peça"]]),
  ["bruno-sa"]),
 ("aparelho-ortodontico", "Aparelho ortodôntico", "Alinha dentes e corrige a mordida.",
  [("Tem idade para usar aparelho?", "Não. Crianças, jovens e adultos podem tratar."),
   ("Quanto tempo usa?", "Em média, de 1 a 3 anos, conforme o caso."),
   ("Metálico ou estético?", "Os dois funcionam. O estético chama menos atenção."),
   ("Qual a frequência das consultas?", "Retornos mensais, em geral [confirmar].")],
  (["", "Metálico", "Estético", "Alinhador"], [["Visibilidade", "Alta", "Média", "Baixa"], ["Removível", "Não", "Não", "Sim"]]),
  ["rafael-campos"]),
 ("alinhadores-invisiveis", "Alinhadores invisíveis", "Placas transparentes que alinham os dentes.",
  [("Funciona para qualquer caso?", "Para a maioria. Casos complexos podem pedir aparelho fixo."),
   ("Quantas horas por dia?", "Cerca de 22 horas. Tira só para comer e escovar."),
   ("Dói?", "Pode apertar nos primeiros dias de cada placa. Passa rápido."),
   ("Vejo o resultado antes?", "Sim. O planejamento digital mostra a previsão do movimento.")],
  (["", "Alinhador", "Aparelho fixo"], [["Estética", "Quase invisível", "Visível"], ["Disciplina do paciente", "Alta", "Menor"], ["Alimentação", "Livre", "Com restrições"]]),
  ["rafael-campos"]),
 ("limpeza-dental", "Limpeza dental", "Remove tártaro e previne problemas na gengiva.",
  [("De quanto em quanto tempo?", "A cada 6 meses, ou como o dentista indicar."),
   ("Limpeza dói?", "Em geral não. Com gengiva sensível, usamos recursos para conforto."),
   ("Inclui flúor?", "Quando indicado, sim."),
   ("Clareia os dentes?", "Remove manchas superficiais, mas não muda a cor do dente.")],
  (["", "Limpeza", "Raspagem profunda"], [["Indicação", "Prevenção", "Doença na gengiva"], ["Sessões", "1", "2 ou mais"]]),
  ["marina-lopes"]),
 ("tratamento-de-canal", "Tratamento de canal", "Salva o dente quando a polpa está comprometida.",
  [("Como sei que preciso de canal?", "Dor forte, sensibilidade que demora a passar ou inchaço. Só o exame confirma."),
   ("Canal dói?", "Com anestesia, o procedimento costuma ser tranquilo. Tira a dor que você já sente."),
   ("Quantas sessões?", "Muitas vezes uma ou duas."),
   ("Depois precisa de coroa?", "Em vários casos, sim, para proteger o dente.")],
  (["", "Tratar o canal", "Extrair"], [["Mantém o dente", "Sim", "Não"], ["Precisa repor depois", "Talvez coroa", "Sim, implante ou prótese"]]),
  ["marina-lopes"]),
 ("periodontia", "Periodontia", "Cuidado da gengiva e do osso que sustenta os dentes.",
  [("Gengiva sangrando é normal?", "Não. É sinal de inflamação e merece avaliação."),
   ("Periodontite tem cura?", "Tem controle. Com tratamento e manutenção, a doença para de avançar."),
   ("Tem relação com outras doenças?", "Sim, a saúde da gengiva conversa com a saúde geral. Seu médico e seu dentista devem trocar informação."),
   ("Como é o tratamento?", "Raspagem, orientação de higiene e retornos de manutenção.")],
  (["", "Gengivite", "Periodontite"], [["Reversível", "Sim", "Controle"], ["Perda óssea", "Não", "Pode haver"]]),
  ["bruno-sa"]),
 ("odontopediatria", "Odontopediatria", "Atendimento para crianças, com calma e no ritmo delas.",
  [("Quando levar ao dentista pela primeira vez?", "Quando nasce o primeiro dente, ou até o primeiro ano de vida."),
   ("E se a criança tiver medo?", "A primeira consulta é de adaptação. Nada é forçado."),
   ("Os pais entram na sala?", "Sim, em geral."),
   ("Precisa tratar dente de leite?", "Sim. Ele guarda o espaço do permanente.")],
  (["", "Consulta de adaptação", "Consulta de tratamento"], [["Objetivo", "Conhecer e confiar", "Cuidar"], ["Duração", "Curta", "Conforme o caso"]]),
  ["marina-lopes"]),
]
TS = {t[0]: t for t in T}

def tslug(s): return f"{s}-{CIDADE_SLUG}"

BLOG = [
 ("implante-ou-ponte-fixa", "Implante ou ponte fixa: qual escolher?", "implante-dentario",
  ["Quando falta um dente, as duas opções mais comuns são o implante e a ponte fixa.",
   "O implante não mexe nos dentes vizinhos e ajuda a preservar o osso. A ponte é mais rápida, mas desgasta os dentes ao lado.",
   "A escolha certa depende do seu osso, da saúde geral e do que você quer. Só a avaliação responde com segurança."]),
 ("gengiva-sangrando-o-que-fazer", "Gengiva sangrando ao escovar: o que fazer", "periodontia",
  ["Sangue na escova não é normal. Na maioria das vezes, é inflamação causada por placa.",
   "Escove com cuidado, use fio dental todos os dias e marque uma avaliação. Não pare de escovar a área que sangra.",
   "Se vier com dor, inchaço ou mau hálito forte, procure atendimento antes."]),
 ("alinhador-ou-aparelho-fixo", "Alinhador ou aparelho fixo?", "alinhadores-invisiveis",
  ["Os dois alinham os dentes. A diferença está na rotina.",
   "O alinhador é quase invisível e removível, mas pede disciplina de uso. O fixo trabalha sozinho, com mais restrições na comida.",
   "O ortodontista indica o melhor para o seu caso depois do planejamento."]),
]

MENU = [("A clínica", "/a-clinica/"), ("Tratamentos", "/tratamentos/"), ("Como funciona", "/como-funciona/"),
        ("Equipe", "/equipe/"), ("Blog", "/blog/"), ("Contato", "/contato/")]

ICON_WA = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3Z"/></svg>'
ICON_TEL = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.2 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1 11.4 11.4 0 0 0 .6 3.6 1 1 0 0 1-.3 1Z"/></svg>'
ICON_CAL = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M7 2h2v2h6V2h2v2h3a1 1 0 0 1 1 1v15a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h3Zm12 8H5v9h14Z"/></svg>'

IMG = {"hero": "photo-1683349370055-7eba66a404c6", "recepcao": "photo-1629909613654-28e377c37b09", "consultorio": "photo-1643660527098-559f89e45a92", "consultorio2": "photo-1598256989800-fe5f95da9787", "instrumentos": "photo-1606811856475-5e6fcdc6e509", "estrutura": "photo-1643660526741-094639fbe53a", "atendimento": "photo-1777331903190-341a3dd0441b", "helena": "photo-1670191069225-f992139f6545", "rafael": "photo-1674775372058-c4c8813c6611", "marina": "photo-1662837775286-7e6258c7c595", "bruno": "photo-1667133295308-9ef24f71952e"}
def img(k, w=1200):
    return f"https://images.unsplash.com/{IMG[k]}?w={w}&q=70&auto=format&fit=crop"
def photo(label, cls="", k=None):
    if k:
        return f'<figure class="ph img {cls}"><img src="{img(k)}" alt="{label}" loading="lazy"><figcaption>Foto ilustrativa · trocar por foto real</figcaption></figure>'
    return f'<div class="ph {cls}" role="img" aria-label="Foto real: {label}"><span>Foto real · {label}</span></div>'

def head(title, desc, path):
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="https://exemplo-clinica.com.br{path}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Dentist","name":CLINICA,"address":ENDERECO,"telephone":TEL,"openingHours":HORARIO,"areaServed":CIDADE}, ensure_ascii=False)}</script>
</head><body>'''

def header(cur):
    links = "".join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{n}</a>' for n, h in MENU)
    return f'''<div class="demo">Demonstração Nuvflow · clínica fictícia · dados marcados [confirmar]</div>
<header class="top"><div class="wrap nav">
<a class="logo" href="/"><span class="mark">L</span>{CLINICA}</a>
<nav class="menu" id="menu">{links}<a class="urg" href="/urgencia-odontologica-{CIDADE_SLUG}/">Urgência</a></nav>
<a class="btn sm" href="/agende-sua-avaliacao/">Agendar avaliação</a>
<button class="burger" aria-label="Abrir menu" aria-controls="menu" aria-expanded="false" onclick="var m=document.getElementById('menu');var o=m.classList.toggle('open');this.setAttribute('aria-expanded',o)"><span></span><span></span><span></span></button>
</div></header><main>'''

def footer(msg):
    trat = "".join(f'<li><a href="/{tslug(t[0])}/">{t[1]}</a></li>' for t in T[:6])
    return f'''</main><footer class="foot"><div class="wrap fgrid">
<div><a class="logo light" href="/"><span class="mark">L</span>{CLINICA}</a><p>Odontologia particular em {BAIRRO}, {CIDADE}. Avaliação com especialista e plano por escrito.</p></div>
<div><h4>Tratamentos</h4><ul>{trat}<li><a href="/tratamentos/">Ver todos</a></li></ul></div>
<div><h4>Clínica</h4><ul><li><a href="/a-clinica/">Sobre</a></li><li><a href="/equipe/">Equipe</a></li><li><a href="/perguntas-frequentes/">Perguntas frequentes</a></li><li><a href="/dentista-{BAIRRO_SLUG}/">Dentista na {BAIRRO}</a></li><li><a href="/privacidade/">Privacidade</a></li></ul></div>
<div><h4>Contato</h4><p>{ENDERECO}<br>{TEL}<br>{HORARIO}</p></div>
</div><div class="wrap legal">{CLINICA} · CNPJ {CNPJ} · Responsável técnica: {RT} · Fotos ilustrativas do Unsplash · Site modelo feito pela Nuvflow</div></footer>
<a class="wa-float" href="{wa(msg)}" target="_blank" rel="noopener">{ICON_WA}<span>Falar no WhatsApp</span></a>
<nav class="mbar" aria-label="Ações rápidas">
<a href="tel:+{WA}">{ICON_TEL}<span>Ligar</span></a>
<a href="/agende-sua-avaliacao/">{ICON_CAL}<span>Agendar</span></a>
<a class="w" href="{wa(msg)}" target="_blank" rel="noopener">{ICON_WA}<span>WhatsApp</span></a>
</nav>
<script src="/assets/app.js" defer></script></body></html>'''

def page(path, title, desc, body, msg, cur=""):
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(head(title, desc, path) + header(cur) + body + footer(msg))

def hero_in(crumb, tag, h1, sub, msg, btn="Agendar pelo WhatsApp", sec="/agende-sua-avaliacao/"):
    cr = " / ".join([f'<a href="/">Início</a>'] + crumb)
    return f'''<section class="hin"><div class="wrap">
<p class="crumb">{cr}</p><span class="tag">{tag}</span><h1>{h1}</h1><p class="lead">{sub}</p>
<div class="row"><a class="btn wa" href="{wa(msg)}" target="_blank" rel="noopener">{ICON_WA} {btn}</a><a class="btn ghost-l" href="{sec}">Ver horários livres</a></div>
</div></section>'''

def cta(msg, h="Vamos olhar o seu caso?", p="Avaliação com especialista, plano por escrito com etapas, prazos e investimento."):
    return f'''<section class="cta"><div class="wrap"><h2>{h}</h2><p>{p}</p>
<div class="row c"><a class="btn wa" href="{wa(msg)}" target="_blank" rel="noopener">{ICON_WA} Agendar pelo WhatsApp</a><a class="btn ghost-l" href="/agende-sua-avaliacao/">Escolher horário</a></div></div></section>'''

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

FAQ = [
 ("Atendimento", [("Vocês atendem convênio?", "Não. A clínica é particular. Isso permite consultas sem pressa e materiais escolhidos caso a caso."),
                  ("Como agendo?", "Pelo WhatsApp ou escolhendo um horário livre na página de agendamento. Fora do horário, deixe seu pedido e respondemos na abertura."),
                  ("Qual o horário?", HORARIO)]),
 ("Avaliação e orçamento", [("A avaliação é paga?", "[confirmar] valor e se é abatido do tratamento."),
                  ("Recebo orçamento por escrito?", "Sim. O plano mostra etapas, prazos e investimento antes de começar."),
                  ("Posso parcelar?", "[confirmar] formas de pagamento aceitas.")]),
 ("Urgência", [("Atendem urgência?", "Sim, dentro do horário, com triagem pelo WhatsApp. Fora do horário, a página de urgência orienta o que fazer."),
               ("Atendem 24 horas?", "Não. Em emergência grave, procure um pronto-socorro.")]),
 ("Conforto e segurança", [("Tenho medo de dentista. E agora?", "Conte isso no agendamento. A consulta é explicada passo a passo e vai no seu ritmo."),
               ("Como é a esterilização?", "Todo instrumental passa por limpeza, embalagem, autoclave e registro por ciclo.")]),
]

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT + "/assets")
    shutil.copy("style.css", OUT + "/assets/style.css")
    shutil.copy("app.js", OUT + "/assets/app.js")

    # ---------- HOME ----------
    msg = f"Olá! Vim pelo site da {CLINICA} e quero agendar uma avaliação."
    grid = "".join(f'<a class="tcard" href="/{tslug(t[0])}/"><span class="n">{i+1:02d}</span><h3>{t[1]}</h3><p>{t[2]}</p><span class="go">Saiba mais →</span></a>' for i, t in enumerate(T))
    eq = "".join(f'<a class="pcard" href="/equipe/{e["slug"]}/"><img class="av" src="{img(e['foto'],300)}" alt="{e['nome']}" loading="lazy"><h3>{e["nome"]}</h3><p>{e["esp"]}</p><small>{e["cro"]} [confirmar]</small></a>' for e in EQUIPE)
    blog = "".join(f'<a class="bcard" href="/blog/{b[0]}/"><span class="tag">Guia</span><h3>{b[1]}</h3><span class="go">Ler →</span></a>' for b in BLOG)
    faq_home = [q for g in FAQ for q in g[1]][:6]
    body = f'''
<section class="hero"><div class="wrap hgrid">
<div><span class="tag">{BAIRRO} · {CIDADE}</span>
<h1>Tratamento odontológico <em>sem surpresa</em> no orçamento.</h1>
<p class="lead">Especialista por área, plano por escrito e horário que você escolhe online, a qualquer hora.</p>
<div class="row"><a class="btn wa" href="{wa(msg)}" target="_blank" rel="noopener">{ICON_WA} Agendar pelo WhatsApp</a><a class="btn ghost" href="/agende-sua-avaliacao/">Ver horários livres</a></div>
<div class="rating" aria-label="Avaliações no Google"><b>★ 4,9</b> no Google · <a href="#avaliacoes">ver avaliações</a> <small>[confirmar nota real]</small></div>
</div>
{photo("Responsável técnica no consultório", "tall", "hero")}
</div></section>
<section class="trust"><div class="wrap tgrid">
<div><b>Particular</b><span>Sem convênios, consulta sem pressa</span></div>
<div><b>Especialistas</b><span>Cada área com seu especialista</span></div>
<div><b>Agenda 24h</b><span>Escolha o horário pelo site</span></div>
<div><b>{BAIRRO}</b><span>Perto do metrô e com estacionamento [confirmar]</span></div>
</div></section>
<section class="sec"><div class="wrap"><div class="shead"><span class="tag">Tratamentos</span><h2>O que cuidamos aqui</h2><a href="/tratamentos/" class="link">Ver página de tratamentos →</a></div><div class="tgrid12">{grid}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="shead"><span class="tag">Como funciona</span><h2>Três passos, sem letra miúda</h2></div>
<ol class="steps"><li><b>Você escolhe o horário</b><p>Pelo site, a qualquer hora, ou pelo WhatsApp em horário comercial.</p></li>
<li><b>Avaliação com especialista</b><p>Exame, fotos e conversa sobre o que você quer.</p></li>
<li><b>Plano por escrito</b><p>Etapas, prazos e investimento antes de qualquer procedimento.</p></li></ol>
<a class="link" href="/como-funciona/">Entender o processo →</a></div></section>
<section class="sec"><div class="wrap split"><div><span class="tag">Quem somos</span><h2>Clínica pequena, atendimento de perto</h2>
<p>A {CLINICA} reúne especialistas que conversam entre si sobre o seu caso. Você não repete a história a cada consulta, e o plano é um só.</p>
<a class="link" href="/a-clinica/">Conhecer a clínica →</a></div>
<div class="pgrid">{photo("Sala de atendimento", "", "recepcao")}{photo("Consultório", "", "consultorio")}{photo("Instrumental esterilizado", "", "instrumentos")}{photo("Equipamento", "", "estrutura")}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="shead"><span class="tag">Biossegurança</span><h2>Cada instrumento, um registro</h2></div>
<ol class="bio"><li><b>01</b>Limpeza e inspeção</li><li><b>02</b>Embalagem individual</li><li><b>03</b>Autoclave com controle</li><li><b>04</b>Registro por ciclo</li><li><b>05</b>Abertura na sua frente</li></ol></div></section>
<section class="sec"><div class="wrap"><div class="shead"><span class="tag">Equipe</span><h2>Quem vai cuidar de você</h2><a class="link" href="/equipe/">Ver equipe →</a></div><div class="pcards">{eq}</div></div></section>
<section class="sec alt" id="avaliacoes"><div class="wrap"><div class="shead"><span class="tag">Avaliações</span><h2>O que pacientes dizem no Google</h2></div>
<div class="reviews"><blockquote>“Depoimento real do Google entra aqui, com autorização.”<cite>Nome do paciente · [confirmar]</cite></blockquote>
<blockquote>“Depoimento real do Google entra aqui, com autorização.”<cite>Nome do paciente · [confirmar]</cite></blockquote>
<blockquote>“Depoimento real do Google entra aqui, com autorização.”<cite>Nome do paciente · [confirmar]</cite></blockquote></div>
<a class="link" href="#" rel="nofollow">Ver todas no Google → [confirmar link]</a></div></section>
<section class="sec"><div class="wrap split"><div><span class="tag">Como chegar</span><h2>Na {BAIRRO}, fácil de chegar</h2><p>{ENDERECO}</p><p>{HORARIO}</p>
<a class="link" href="https://maps.google.com/?q={urllib.parse.quote(CLINICA + ' ' + CIDADE)}" target="_blank" rel="noopener">Abrir rota no mapa →</a></div>
<div class="map" data-q="{CLINICA} {CIDADE}"><button class="btn ghost" type="button">Carregar mapa</button><small>O mapa só carrega se você pedir.</small></div></div></section>
<section class="sec alt"><div class="wrap"><div class="shead"><span class="tag">Blog</span><h2>Guias para decidir com calma</h2><a class="link" href="/blog/">Ver blog →</a></div><div class="bcards">{blog}</div></div></section>
<section class="sec"><div class="wrap narrow"><div class="shead"><span class="tag">Dúvidas</span><h2>Perguntas frequentes</h2></div>{faq_html(faq_home)}<a class="link" href="/perguntas-frequentes/">Todas as perguntas →</a></div></section>
{cta(msg)}'''
    page("/", f"Dentista na {BAIRRO}, {CIDADE} | {CLINICA}", f"Clínica odontológica particular na {BAIRRO}, {CIDADE}. Especialistas, plano por escrito e agenda online.", body, msg)

    # ---------- TRATAMENTOS INDEX ----------
    m = f"Olá! Vim pela página de tratamentos da {CLINICA} e quero uma avaliação."
    rows = "".join(f'<a class="tcard" href="/{tslug(t[0])}/"><span class="n">{i+1:02d}</span><h3>{t[1]}</h3><p>{t[2]}</p><small>{", ".join(EQ[r]["nome"] for r in t[5])}</small><span class="go">Saiba mais →</span></a>' for i, t in enumerate(T))
    body = hero_in(["Tratamentos"], "Tratamentos", f"Tratamentos odontológicos em {CIDADE}", "Todos os tratamentos num só lugar, com o especialista responsável por cada um.", m) + \
        f'<section class="sec"><div class="wrap"><div class="tgrid12">{rows}</div></div></section>' + cta(m)
    page("/tratamentos/", f"Tratamentos odontológicos em {CIDADE} | {CLINICA}", "Lista de tratamentos da clínica com especialista responsável.", body, m, "/tratamentos/")

    # ---------- PAGINAS DE TRATAMENTO ----------
    for t in T:
        s, nome, resumo, qa, (cab, linhas), resp = t
        m = f"Olá! Vim pela página de {nome.lower()} da {CLINICA} e quero uma avaliação."
        qs = "".join(f'<article class="qa"><span class="n">{i+1:02d}</span><div><h2>{q}</h2><p>{a}</p></div></article>' for i, (q, a) in enumerate(qa))
        th = "".join(f"<th>{c}</th>" for c in cab)
        tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in linhas)
        pro = "".join(f'<a class="pcard" href="/equipe/{EQ[r]["slug"]}/"><img class="av" src="{img(EQ[r]['foto'],300)}" alt="{EQ[r]['nome']}" loading="lazy"><h3>{EQ[r]["nome"]}</h3><p>{EQ[r]["esp"]}</p><small>{EQ[r]["cro"]} [confirmar]</small></a>' for r in resp)
        outros = "".join(f'<a href="/{tslug(o[0])}/">{o[1]}</a>' for o in T if o[0] != s)
        fq = [("Preciso de avaliação antes?", "Sim. Só a avaliação define se o tratamento é indicado para você."),
              ("Vocês informam o investimento?", "Sim, por escrito, depois da avaliação. Não divulgamos preço sem ver o caso."),
              ("Atendem convênio?", "Não. A clínica é particular.")]
        body = hero_in([f'<a href="/tratamentos/">Tratamentos</a>', nome], f"Tratamento · {BAIRRO}", f"{nome} em {CIDADE}", resumo, m) + f'''
<section class="sec"><div class="wrap narrow">{qs}
<h2 class="h2s">Comparativo</h2><div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
<p class="note">Valores de tempo são estimativas. O plano individual confirma.</p>
<h2 class="h2s">Profissionais responsáveis</h2><div class="pcards">{pro}</div>
<h2 class="h2s">Perguntas frequentes</h2>{faq_html(fq)}
<div class="review"><b>Revisão clínica</b> · {EQ[resp[0]]["nome"]}, {EQ[resp[0]]["cro"]} [confirmar] · revisado em {REVISAO}. Conteúdo informativo, não substitui consulta.</div>
<h2 class="h2s">Outros tratamentos</h2><div class="chips">{outros}</div>
</div></section>''' + cta(m, f"Quer saber se {nome.lower()} é para você?")
        page(f"/{tslug(s)}/", f"{nome} em {CIDADE} | {CLINICA}", f"{nome} na {BAIRRO}, {CIDADE}. {resumo}", body, m, "/tratamentos/")

    # ---------- A CLINICA ----------
    m = f"Olá! Vim pela página sobre a {CLINICA} e quero agendar."
    body = hero_in(["A clínica"], "A clínica", f"Uma clínica feita para explicar antes de tratar", "Especialistas que conversam entre si, estrutura própria e plano por escrito.", m) + f'''
<section class="sec"><div class="wrap split"><div><h2>Nossa forma de trabalhar</h2>
<p>[confirmar] história da clínica, ano de fundação e o que motivou a criação.</p>
<ul class="check"><li>Avaliação com especialista da área</li><li>Plano com etapas, prazos e investimento</li><li>Clínica particular, sem convênios</li><li>Agenda online aberta 24 horas</li></ul></div>
<div class="pgrid">{photo("Conversa antes do tratamento", "", "atendimento")}{photo("Consultório 1", "", "consultorio")}{photo("Consultório 2", "", "consultorio2")}{photo("Instrumental esterilizado", "", "instrumentos")}</div></div></section>
<section class="sec alt"><div class="wrap"><h2>Biossegurança</h2><ol class="bio"><li><b>01</b>Limpeza e inspeção</li><li><b>02</b>Embalagem individual</li><li><b>03</b>Autoclave com controle</li><li><b>04</b>Registro por ciclo</li><li><b>05</b>Abertura na sua frente</li></ol></div></section>''' + cta(m)
    page("/a-clinica/", f"A clínica | {CLINICA} – {BAIRRO}, {CIDADE}", "Conheça a estrutura e a forma de trabalhar da clínica.", body, m, "/a-clinica/")

    # ---------- COMO FUNCIONA ----------
    m = f"Olá! Li como funciona o atendimento da {CLINICA} e quero agendar."
    steps = [("Você escolhe o horário", "Na página de agendamento, a qualquer hora, ou pelo WhatsApp em horário comercial."),
             ("Recepção confirma", "Confirmamos por WhatsApp e enviamos o endereço e o que levar."),
             ("Avaliação com especialista", "Exame clínico, fotos e, se preciso, pedido de exame de imagem."),
             ("Plano por escrito", "Etapas, prazos e investimento. Você leva para casa e decide com calma."),
             ("Tratamento e revisão", "Cada etapa com data. No fim, retorno de revisão marcado.")]
    qs = "".join(f'<article class="qa"><span class="n">{i+1:02d}</span><div><h2>{a}</h2><p>{b}</p></div></article>' for i, (a, b) in enumerate(steps))
    body = hero_in(["Como funciona"], "Processo", "Como funciona, do primeiro contato ao fim do tratamento", "Sem orçamento surpresa: você sabe cada etapa antes de começar.", m) + \
        f'<section class="sec"><div class="wrap narrow">{qs}<div class="review"><b>Limites claros</b> · Não fazemos diagnóstico pelo WhatsApp e não divulgamos preço sem avaliação.</div></div></section>' + cta(m)
    page("/como-funciona/", f"Como funciona | {CLINICA}", "Etapas do atendimento, do agendamento ao plano por escrito.", body, m, "/como-funciona/")

    # ---------- EQUIPE ----------
    m = f"Olá! Vi a equipe da {CLINICA} e quero agendar."
    body = hero_in(["Equipe"], "Equipe", "Especialistas por área", "Cada tratamento tem um responsável. Conheça quem vai cuidar de você.", m) + \
        f'<section class="sec"><div class="wrap"><div class="pcards">{eq}</div></div></section>' + cta(m)
    page("/equipe/", f"Equipe | {CLINICA}", "Dentistas especialistas da clínica, com CRO.", body, m, "/equipe/")
    for e in EQUIPE:
        m = f"Olá! Quero agendar uma avaliação com {e['nome']}."
        tl = "".join(f'<a href="/{tslug(x)}/">{TS[x][1]}</a>' for x in e["trat"])
        fl = "".join(f"<li>{x}</li>" for x in e["form"])
        body = hero_in([f'<a href="/equipe/">Equipe</a>', e["nome"]], e["cro"] + " [confirmar]", e["nome"], e["esp"], m, f"Agendar com {e['nome'].split()[0]} {e['nome'].split()[1]}") + f'''
<section class="sec"><div class="wrap split"><div><h2>Formação</h2><ul class="check">{fl}</ul><h2 class="h2s">Tratamentos</h2><div class="chips">{tl}</div></div>
{photo(e["nome"], "tall", e["foto"])}</div></section>''' + cta(m)
        page(f"/equipe/{e['slug']}/", f"{e['nome']} – {e['esp']} | {CLINICA}", f"{e['nome']}, {e['esp']} em {CIDADE}.", body, m, "/equipe/")

    # ---------- URGENCIA ----------
    m = f"Olá! Estou com dor e preciso de atendimento de urgência na {CLINICA}."
    body = hero_in(["Urgência"], "Urgência odontológica", f"Dor de dente em {CIDADE}: o que fazer agora", "Atendemos urgência no horário de funcionamento, com triagem pelo WhatsApp.", m, "Pedir triagem no WhatsApp") + f'''
<section class="sec"><div class="wrap narrow">
<div class="alert"><b>Emergência grave?</b> Inchaço que dificulta respirar ou engolir, sangramento que não para ou trauma no rosto: procure um pronto-socorro ou ligue 192.</div>
<div class="status" id="status" data-open="8-19" data-sat="8-12"></div>
<article class="qa"><span class="n">01</span><div><h2>Dentro do horário</h2><p>Mande mensagem no WhatsApp contando o que sente. A recepção faz a triagem e encaixa você no mesmo dia, quando possível.</p></div></article>
<article class="qa"><span class="n">02</span><div><h2>À noite ou no fim de semana</h2><p>Deixe seu pedido no formulário abaixo. Respondemos na abertura, por ordem de gravidade. Enquanto isso: compressa fria por fora, sem calor no rosto, e analgésico só se já usado antes e com orientação médica.</p></div></article>
<article class="qa"><span class="n">03</span><div><h2>Dente quebrou ou caiu</h2><p>Guarde o pedaço em leite ou soro e venha o quanto antes. Não esfregue a raiz.</p></div></article>
<h2 class="h2s">Deixar pedido fora do horário</h2>
<form class="form" data-wa="{WA}" data-kind="urgencia"><label>Nome<input name="nome" required autocomplete="name"></label><label>WhatsApp<input name="tel" required inputmode="tel" autocomplete="tel"></label><label>O que está sentindo?<textarea name="msg" rows="3" required></textarea></label><button class="btn wa" type="submit">{ICON_WA} Enviar pedido</button><p class="ok" hidden>Pedido pronto. Abrimos o WhatsApp com a mensagem para você enviar.</p></form>
<p class="note">Não atendemos 24 horas. [confirmar] se haverá resposta automática no WhatsApp fora do horário.</p>
</div></section>''' + cta(m, "Está com dor agora?", "Mande mensagem. A triagem diz se dá para encaixar hoje.")
    page(f"/urgencia-odontologica-{CIDADE_SLUG}/", f"Urgência odontológica em {CIDADE} | {CLINICA}", "O que fazer com dor de dente, dentro e fora do horário.", body, m)

    # ---------- AGENDAMENTO ----------
    m = f"Olá! Quero agendar uma avaliação na {CLINICA}."
    opts = "".join(f'<option>{t[1]}</option>' for t in T)
    body = hero_in(["Agendar avaliação"], "Agenda online", "Escolha o melhor horário", "Agenda aberta 24 horas. A recepção confirma pelo WhatsApp.", m, "Prefiro falar no WhatsApp", "#sched") + f'''
<section class="sec"><div class="wrap narrow">
<div class="sched" id="sched">
<label>Tratamento de interesse<select id="s-trat"><option>Não sei ainda, quero avaliação</option>{opts}</select></label>
<div class="days" id="days" role="listbox" aria-label="Dias"></div>
<div class="slots" id="slots" role="listbox" aria-label="Horários"></div>
<form class="form" id="s-form" data-wa="{WA}" data-kind="agenda"><label>Nome<input name="nome" required autocomplete="name"></label><label>WhatsApp<input name="tel" required inputmode="tel" autocomplete="tel"></label>
<p class="pick" id="pick">Escolha um dia e um horário.</p>
<button class="btn wa" type="submit">{ICON_WA} Confirmar pelo WhatsApp</button><p class="ok" hidden>Pedido pronto. Abrimos o WhatsApp para você confirmar.</p></form>
</div>
<p class="note">Demonstração: horários simulados. Na versão real, a agenda conecta ao sistema da clínica [confirmar sistema] e bloqueia horários ocupados.</p>
</div></section>'''
    page("/agende-sua-avaliacao/", f"Agendar avaliação | {CLINICA}", "Escolha dia e horário da sua avaliação online.", body, m)

    # ---------- CONTATO ----------
    m = f"Olá! Vim pela página de contato da {CLINICA}."
    body = hero_in(["Contato"], "Contato", "Fale com a gente", "WhatsApp, telefone ou agenda online. Escolha o que for mais fácil.", m) + f'''
<section class="sec"><div class="wrap split"><div>
<div class="clist"><div><b>WhatsApp</b><a href="{wa(m)}" target="_blank" rel="noopener">{TEL}</a></div><div><b>Telefone</b><a href="tel:+{WA}">{TEL}</a></div>
<div><b>Endereço</b><span>{ENDERECO}</span></div><div><b>Horário</b><span>{HORARIO}</span></div><div><b>Agenda online</b><a href="/agende-sua-avaliacao/">Escolher horário, 24h</a></div></div></div>
<div class="map" data-q="{CLINICA} {CIDADE}"><button class="btn ghost" type="button">Carregar mapa</button><small>O mapa só carrega se você pedir.</small></div></div></section>'''
    page("/contato/", f"Contato | {CLINICA} – {BAIRRO}", "Endereço, telefone, WhatsApp e horários.", body, m, "/contato/")

    # ---------- FAQ ----------
    m = f"Olá! Li as perguntas frequentes da {CLINICA} e tenho uma dúvida."
    groups = "".join(f'<h2 class="h2s">{g}</h2>{faq_html(items)}' for g, items in FAQ)
    body = hero_in(["Perguntas frequentes"], "Dúvidas", "Perguntas frequentes", "Se a sua dúvida não estiver aqui, mande no WhatsApp.", m, "Perguntar no WhatsApp") + \
        f'<section class="sec"><div class="wrap narrow">{groups}</div></section>' + cta(m)
    page("/perguntas-frequentes/", f"Perguntas frequentes | {CLINICA}", "Convênio, orçamento, urgência e agendamento.", body, m)

    # ---------- BLOG ----------
    m = f"Olá! Vim pelo blog da {CLINICA}."
    cards = "".join(f'<a class="bcard" href="/blog/{b[0]}/"><span class="tag">Guia</span><h3>{b[1]}</h3><span class="go">Ler →</span></a>' for b in BLOG)
    body = hero_in(["Blog"], "Blog", "Guias para decidir com calma", "Comparativos e sintomas explicados sem complicação.", m) + \
        f'<section class="sec"><div class="wrap"><div class="bcards">{cards}</div></div></section>'
    page("/blog/", f"Blog | {CLINICA}", "Guias de saúde bucal e comparativos de tratamento.", body, m, "/blog/")
    for b in BLOG:
        t = TS[b[2]]
        m = f"Olá! Li o artigo \"{b[1]}\" e quero uma avaliação."
        ps = "".join(f"<p>{p}</p>" for p in b[3])
        body = hero_in([f'<a href="/blog/">Blog</a>', b[1]], "Guia", b[1], f"Leitura de 2 minutos · revisado em {REVISAO}", m) + f'''
<section class="sec"><div class="wrap narrow prose">{ps}
<div class="review"><b>Revisão clínica</b> · {EQ[t[5][0]]["nome"]}, {EQ[t[5][0]]["cro"]} [confirmar] · {REVISAO}.</div>
<p><a class="link" href="/{tslug(t[0])}/">Ver página de {t[1].lower()} →</a></p></div></section>''' + cta(m)
        page(f"/blog/{b[0]}/", f"{b[1]} | {CLINICA}", b[3][0], body, m, "/blog/")

    # ---------- BAIRRO ----------
    m = f"Olá! Moro perto da {BAIRRO} e quero agendar na {CLINICA}."
    viz = ["Asa Sul", "Lago Norte", "Noroeste", "Sudoeste", "Cruzeiro", "Sobradinho"]
    body = hero_in([f"Dentista na {BAIRRO}"], "Atendimento local", f"Dentista na {BAIRRO}, {CIDADE}", "Clínica particular com especialistas, a poucos minutos de você.", m) + f'''
<section class="sec"><div class="wrap split"><div><h2>Como chegar</h2><p>{ENDERECO}</p><p>[confirmar] referência próxima, linhas de ônibus e estacionamento.</p>
<h2 class="h2s">Atendemos pacientes de</h2><div class="chips">{"".join(f"<span>{v}</span>" for v in viz)}</div>
<h2 class="h2s">Tratamentos mais procurados</h2><div class="chips">{"".join(f'<a href="/{tslug(t[0])}/">{t[1]}</a>' for t in T[:6])}</div></div>
<div class="map" data-q="{CLINICA} {BAIRRO} {CIDADE}"><button class="btn ghost" type="button">Carregar mapa</button><small>O mapa só carrega se você pedir.</small></div></div></section>''' + cta(m)
    page(f"/dentista-{BAIRRO_SLUG}/", f"Dentista na {BAIRRO}, {CIDADE} | {CLINICA}", f"Clínica odontológica na {BAIRRO}, {CIDADE}.", body, m)

    # ---------- PRIVACIDADE ----------
    m = f"Olá! Tenho uma dúvida sobre privacidade na {CLINICA}."
    body = hero_in(["Privacidade"], "LGPD", "Política de privacidade", "Como tratamos os dados que você envia pelo site.", m) + \
        '<section class="sec"><div class="wrap narrow prose"><p>[confirmar] texto revisado por profissional jurídico.</p><p>Os formulários deste site não guardam dados: eles montam uma mensagem e abrem o WhatsApp para você enviar. O mapa só carrega com o seu clique.</p></div></section>'
    page("/privacidade/", f"Privacidade | {CLINICA}", "Política de privacidade.", body, m)

    # 404, vercel, robots
    with open(OUT + "/404.html", "w") as f:
        f.write(head("Página não encontrada", "", "/404") + header("") + hero_in(["404"], "404", "Página não encontrada", "Talvez a página tenha mudado de lugar.", msg) + footer(msg))
    with open(OUT + "/vercel.json", "w") as f:
        json.dump({"trailingSlash": True, "redirects": [{"source": "/tratamento", "destination": "/tratamentos/", "permanent": True}],
                   "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex"}, {"key": "X-Content-Type-Options", "value": "nosniff"}, {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}]}]}, f, indent=1)
    with open(OUT + "/robots.txt", "w") as f:
        f.write("User-agent: *\nDisallow: /\n")
    n = sum(1 for r, d, fs in os.walk(OUT) for x in fs if x == "index.html")
    print("paginas:", n)

build()

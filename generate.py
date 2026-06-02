import os

BASE = r"H:\Diego obsidian\agencialocalweb\clients\ju-doceria-trindade\site\src\pages"
WA_BASE = "https://wa.me/5562996358321?text="

SERVICES = {
    "doces-caseiros": ("Doces Caseiros em Trindade GO", "Doces Caseiros Artesanais", "Doces caseiros artesanais em Trindade GO. Brigadeiros, beijinhos, doces de fruta e muito mais. Receita da mamae.", "&#127856;", "Nossos doces caseiros sao feitos com receitas de familia, ingredientes selecionados e muito amor.", ["Brigadeiro tradicional", "Brigadeiro gourmet", "Beijinho de coco", "Doce de leite caseiro", "Cajuzinho", "Olho de sogra", "Trufas artesanais", "Doces de fruta"]),
    "bolos-artesanais": ("Bolos Artesanais em Trindade GO", "Bolos Artesanais Caseiros", "Bolos artesanais caseiros em Trindade GO. Bolo de chocolate, laranja, cenoura. WhatsApp (62) 99635-8321.", "&#127874;", "Bolos fofinhos com sabor de vovo, feitos com receitas que passam de geracao.", ["Bolo de chocolate", "Bolo de laranja", "Bolo de cenoura", "Bolo de coco", "Bolo de banana", "Naked cake", "Bolo recheado", "Bolo de formatura"]),
    "doces-para-festas": ("Doces para Festas em Trindade GO", "Doces para Festas e Eventos", "Doces para festas em Trindade GO. Tabela de quantidades, aniversario, casamento. WhatsApp (62) 99635-8321.", "&#127880;", "Doces para festas com tabela de quantidades por evento.", ["Doces para aniversario", "Doces para casamento", "Doces para churrasco", "Baby shower", "Evento corporativo", "Tabela de quantidades", "Arranjos e decoracao", "Embalagens personalizadas"]),
    "tortas-doces": ("Tortas Doces em Trindade GO", "Tortas Doces Artesanais", "Tortas doces artesanais em Trindade GO. Torta de limao, chocolate, doce de leite. WhatsApp (62) 99635-8321.", "&#129472;", "Tortas doces com massa crocante e recheio generoso.", ["Torta de limao", "Torta de chocolate", "Torta de doce de leite", "Torta de morango", "Torta holandesa", "Torta de maca", "Torta gelada", "Torta salgada"]),
    "encomendas-de-doces": ("Encomendas de Doces em Trindade GO", "Encomendas de Doces Caseiros", "Encomende doces caseiros em Trindade GO. WhatsApp (62) 99635-8321.", "&#128230;", "Encomendar doces caseiros nunca foi tao facil.", ["Encomenda por WhatsApp", "Prazo: 3 dias para festas", "Entrega em Trindade e regiao", "Pagamento na entrega", "Cardapio personalizado", "Prova antes do evento", "Embalagens especiais", "Atendimento personalizado"]),
    "cestas-cafe-manha": ("Cestas de Cafe da Manha em Trindade GO", "Cestas de Cafe da Manha", "Cestas de cafe da manha em Trindade GO. WhatsApp (62) 99635-8321.", "&#9749;", "Cestas de cafe da manha completas para surpreender quem voce ama.", ["Cesta classica", "Cesta premium", "Cesta para aniversario", "Cesta romantica", "Cesta corporativa", "Itens artesanais", "Entrega com surpresa", "Mensagem personalizada"]),
    "brigadeiro-gourmet": ("Brigadeiro Gourmet em Trindade GO", "Brigadeiro Gourmet Artesanal", "Brigadeiro gourmet artesanal em Trindade GO. WhatsApp (62) 99635-8321.", "&#127852;", "O brigadeiro da Ju e feito com chocolate nobre e receita da mamae.", ["Brigadeiro tradicional", "Brigadeiro de ninho", "Brigadeiro de pistache", "Brigadeiro de cafe", "Brigadeiro de maracuja", "Brigadeiro de nutella", "Brigadeiro vegano", "Kit festa"]),
}

CITIES = {"goiania": ("Goiania", "GO", "130km de Trindade"), "anapolis": ("Anapolis", "GO", "100km de Trindade"), "itumbiara": ("Itumbiara", "GO", "200km de Trindade")}

BAIRROS = ["Centro", "Vila Sao Jose", "Setor Central", "Jardim Americano", "Residencial Alvorada", "Setor Leste", "Vila Boa Esperanca", "Jardim Goias", "Residencial Embaixador", "Setor Sul", "Vila Santa Cruz", "Jardim Tropical", "Setor Norte", "Residencial Florenca", "Vila Maria"]

BLOGS = [
    ("como-fazer-brigadeiro-perfeito", "Como Fazer Brigadeiro Perfeito: 7 Segredos da Ju", "Aprenda os 7 segredos para fazer brigadeiro perfeito."),
    ("receita-doce-de-leite-caseiro", "Receita de Doce de Leite Caseiro: Tradicao Goiana", "Receita de doce de leite caseiro no fogao."),
    ("bolo-caseiro-fofinho", "Bolo Caseiro Fofinho: Receita que Nunca Falha", "A receita de bolo caseiro que nunca falha."),
    ("doces-para-festa-quantidades", "Doces para Festa: Tabela de Quantidades", "Tabela completa de quantidades de doces para festas."),
    ("torta-de-limao-facil", "Torta de Limao Facil: Receita Rapida e Cremosa", "Receita de torta de limao facil e cremosa."),
    ("cesta-cafe-manha-como-montar", "Como Montar Cesta de Cafe da Manha", "Guia completo para montar cesta de cafe da manha."),
    ("aula-de-culinaria-oque-esperar", "Aula de Culinaria: O Que Esperar", "O que esperar da sua primeira aula de culinaria."),
    ("diferenca-brigadeiro-tradicional-gourmet", "Brigadeiro Tradicional vs Gourmet", "Entenda a diferenca entre brigadeiro tradicional e gourmet."),
    ("doces-caseiros-goiania-onde-encomendar", "Doces Caseiros em Goiania: Onde Encomendar", "Guia dos melhores doces caseiros em Goiania."),
    ("confeitaria-artesanal-o-que-e", "Confeitaria Artesanal: O Que E", "Confeitaria artesanal vs industrial."),
]

count = 0

def slugify(s):
    return s.lower().replace(" ", "-").replace("ã","a").replace("é","e").replace("í","i").replace("ó","o").replace("ú","u").replace("ç","c").replace("â","a").replace("ê","e").replace("ô","o")

def write_page(path_dir, content):
    global count
    os.makedirs(path_dir, exist_ok=True)
    with open(os.path.join(path_dir, "index.astro"), "w", encoding="utf-8") as f:
        f.write(content)
    count += 1

# Service pages
for slug, (title, h1, desc, emoji, intro, items) in SERVICES.items():
    wa = WA_BASE + f"Oi%20Ju!%20Quero%20encomendar%20{title.split()[0].lower()}"
    items_html = "\n".join([f'        <div class="card"><h3>{item}</h3><p>Feito com ingredientes selecionados e receita da mamae.</p></div>' for item in items])
    html = f"""---
import MainLayout from '../../layouts/MainLayout.astro';
const WA_LINK = "{wa}";
---
<MainLayout title="{title} | Ju dOCERIA" description="{desc}">
  <section class="section">
    <div class="container">
      <span class="hero-emoji">{emoji}</span>
      <h1>{h1}</h1>
      <p class="intro">{intro}</p>
      <a href={{WA_LINK}} target="_blank" rel="noopener" class="btn btn-whatsapp">Encomendar pelo WhatsApp</a>
    </div>
  </section>
  <section class="section section-alt">
    <div class="container">
      <h2>O que oferecemos</h2>
      <div class="grid-2">
{items_html}
      </div>
    </div>
  </section>
  <section class="section cta-final">
    <div class="container cta-inner">
      <h2>Quer encomendar?</h2>
      <a href={{WA_LINK}} target="_blank" rel="noopener" class="btn btn-whatsapp">WhatsApp (62) 99635-8321</a>
    </div>
  </section>
</MainLayout>
<style>
  .hero-emoji {{ font-size: 4rem; display: block; text-align: center; margin-bottom: 1rem; }}
  h1 {{ text-align: center; margin-bottom: 1rem; }}
  .intro {{ text-align: center; max-width: 600px; margin: 0 auto 2rem; color: var(--color-text-muted); font-size: 1.1rem; }}
  .btn-whatsapp {{ display: block; width: fit-content; margin: 0 auto 2rem; }}
  h2 {{ text-align: center; margin-bottom: 2rem; }}
  .section-alt {{ background: var(--color-surface); }}
  .cta-final {{ background: linear-gradient(135deg, var(--color-primary), hsl(350,70%,55%)); }}
  .cta-inner {{ text-align: center; color: white; }}
  .cta-inner h2 {{ color: white; margin-bottom: 1.5rem; }}
  .cta-inner .btn-whatsapp {{ background: white; color: var(--color-primary); }}
</style>"""
    write_page(f"{BASE}/servicos/{slug}", html)

# City pages
for slug, (name, state, dist) in CITIES.items():
    wa = WA_BASE + f"Oi%20Ju!%20Quero%20encomendar%20doces%20em%20{name}"
    html = f"""---
import MainLayout from '../../layouts/MainLayout.astro';
---
<MainLayout title="Doces Caseiros em {name} {state} | Ju dOCERIA" description="Doces caseiros em {name} {state}. Entrega em {dist}. WhatsApp (62) 99635-8321.">
  <section class="section">
    <div class="container">
      <h1>Doces Caseiros em {name} - {state}</h1>
      <p>A Ju dOCERIA entrega doces artesanais em {name}. Receitas de familia, ingredientes selecionados. {dist}.</p>
      <a href="{wa}" target="_blank" rel="noopener" class="btn btn-whatsapp">Encomendar em {name}</a>
    </div>
  </section>
  <section class="section section-alt">
    <div class="container">
      <h2>Cardapio para {name}</h2>
      <div class="grid-3">
        <a href="/servicos/doces-caseiros/" class="card"><h3>&#127856; Doces Caseiros</h3></a>
        <a href="/servicos/bolos-artesanais/" class="card"><h3>&#127874; Bolos Artesanais</h3></a>
        <a href="/servicos/doces-para-festas/" class="card"><h3>&#127880; Doces para Festas</h3></a>
        <a href="/servicos/tortas-doces/" class="card"><h3>&#129472; Tortas</h3></a>
        <a href="/servicos/brigadeiro-gourmet/" class="card"><h3>&#127852; Brigadeiro Gourmet</h3></a>
        <a href="/servicos/cestas-cafe-manha/" class="card"><h3>&#9749; Cestas Cafe</h3></a>
      </div>
    </div>
  </section>
</MainLayout>
<style>
  h1 {{ text-align: center; margin-bottom: 1.5rem; }}
  p {{ text-align: center; max-width: 600px; margin: 0 auto 1.5rem; color: var(--color-text-muted); }}
  .btn-whatsapp {{ display: block; width: fit-content; margin: 1rem auto; }}
  .section-alt {{ background: var(--color-surface); }}
</style>"""
    write_page(f"{BASE}/cidades/{slug}", html)

# Bairro pages
for bairro in BAIRROS:
    bslug = slugify(bairro)
    wa = WA_BASE + f"Oi%20Ju!%20Moro%20no%20{bairro}%20e%20quero%20encomendar%20doces"
    html = f"""---
import MainLayout from '../../layouts/MainLayout.astro';
---
<MainLayout title="Doces Caseiros no {bairro} - Trindade GO | Ju dOCERIA" description="Doces caseiros no {bairro}, Trindade GO. Encomende pelo WhatsApp (62) 99635-8321.">
  <section class="section">
    <div class="container">
      <h1>Doces Caseiros no {bairro}</h1>
      <p>A Ju dOCERIA entrega doces artesanais no {bairro}, Trindade-GO. Receita da mamae, sabor de casa.</p>
      <a href="{wa}" target="_blank" rel="noopener" class="btn btn-whatsapp">Encomendar no {bairro}</a>
    </div>
  </section>
  <section class="section section-alt">
    <div class="container">
      <div class="grid-3">
        <a href="/servicos/doces-caseiros/" class="card"><h3>&#127856; Doces Caseiros</h3></a>
        <a href="/servicos/bolos-artesanais/" class="card"><h3>&#127874; Bolos</h3></a>
        <a href="/servicos/doces-para-festas/" class="card"><h3>&#127880; Festas</h3></a>
      </div>
    </div>
  </section>
</MainLayout>
<style>
  h1 {{ text-align: center; margin-bottom: 1.5rem; }}
  p {{ text-align: center; max-width: 600px; margin: 0 auto 1.5rem; color: var(--color-text-muted); }}
  .btn-whatsapp {{ display: block; width: fit-content; margin: 1rem auto; }}
  .section-alt {{ background: var(--color-surface); }}
</style>"""
    write_page(f"{BASE}/trindade/{bslug}", html)

# Blog posts
for bslug, btitle, bdesc in BLOGS:
    wa = WA_BASE + "Oi%20Ju!%20Vi%20seu%20site%20e%20quero%20encomendar%20doces"
    html = f"""---
import MainLayout from '../../layouts/MainLayout.astro';
---
<MainLayout title="{btitle} | Ju dOCERIA" description="{bdesc}">
  <section class="section">
    <div class="container blog-post">
      <h1>{btitle}</h1>
      <p>A Ju dOCERIA compartilha receitas e dicas de confeitaria artesanal em Trindade GO. Cada doce e feito com receita da mamae e ingredientes selecionados.</p>
      <p>Quer aprender mais? A Ju oferece aulas de culinaria presenciais em Trindade GO.</p>
      <h2>Sobre a Ju dOCERIA</h2>
      <p>Doces caseiros feitos com receitas de familia. Brigadeiros gourmet, bolos artesanais, tortas doces e mais.</p>
      <a href="{wa}" target="_blank" rel="noopener" class="btn btn-whatsapp">Encomendar Doces</a>
    </div>
  </section>
</MainLayout>
<style>
  .blog-post {{ max-width: 720px; }}
  .blog-post h1 {{ margin-bottom: 1.5rem; }}
  .blog-post p {{ margin-bottom: 1rem; color: var(--color-text-muted); line-height: 1.7; }}
  .blog-post h2 {{ margin: 2rem 0 1rem; font-size: 1.5rem; }}
  .btn-whatsapp {{ display: block; width: fit-content; margin: 2rem auto 0; }}
</style>"""
    write_page(f"{BASE}/guia/{bslug}", html)

# Static pages
wa_main = WA_BASE + "Oi%20Ju!%20Quero%20encomendar%20doces"

write_page(f"{BASE}/sobre", f"""---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Sobre a Ju dOCERIA - Doces Caseiros em Trindade GO" description="Conheca a historia da Ju dOCERIA. Doces com receita da mamae em Trindade GO.">
  <section class="section"><div class="container static-page">
    <h1>Sobre a Ju dOCERIA</h1>
    <p>A Ju dOCERIA nasceu do amor pelos doces caseiros. Com as receitas da mamae, que aprendera com a avo, cada doce carrega a tradicao de geracoes.</p>
    <p>Ju Cristina Resende comecou fazendo doces para a familia. Hoje atende Trindade, Goiania e toda a regiao.</p>
    <h2>Nossa Missao</h2>
    <p>Levar o sabor dos doces caseiros de familia para cada mesa. Com amor, tradicao e ingredientes de qualidade.</p>
    <a href="{wa_main}" target="_blank" rel="noopener" class="btn btn-whatsapp">Falar com a Ju</a>
  </div></section>
</MainLayout>
<style>
  .static-page {{ max-width: 720px; }}
  .static-page h1 {{ margin-bottom: 1.5rem; }}
  .static-page p {{ margin-bottom: 1rem; color: var(--color-text-muted); line-height: 1.7; }}
  .static-page h2 {{ margin: 2rem 0 1rem; }}
  .btn-whatsapp {{ display: block; width: fit-content; margin: 2rem auto 0; }}
</style>""")

write_page(f"{BASE}/contato", f"""---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Contato - Ju dOCERIA Trindade GO" description="Entre em contato com a Ju dOCERIA. WhatsApp (62) 99635-8321.">
  <section class="section"><div class="container static-page">
    <h1>Contato</h1>
    <p>Encomende seus doces pelo WhatsApp. Seg-Sab, 8h as 18h.</p>
    <div class="grid-3" style="margin-top:2rem">
      <a href="https://wa.me/5562996358321" target="_blank" rel="noopener" class="card" style="text-align:center">
        <span style="font-size:2.5rem">&#128241;</span><h3>WhatsApp</h3><p>(62) 99635-8321</p>
      </a>
      <a href="mailto:tomazcristina05@gmail.com" class="card" style="text-align:center">
        <span style="font-size:2.5rem">&#128231;</span><h3>Email</h3><p>tomazcristina05@gmail.com</p>
      </a>
      <div class="card" style="text-align:center">
        <span style="font-size:2.5rem">&#128205;</span><h3>Localizacao</h3><p>Trindade, GO</p>
      </div>
    </div>
  </div></section>
</MainLayout>
<style>
  .static-page {{ max-width: 720px; }}
  .static-page h1 {{ margin-bottom: 1.5rem; }}
  .static-page p {{ margin-bottom: 1rem; color: var(--color-text-muted); }}
</style>""")

write_page(f"{BASE}/faq", """---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Perguntas Frequentes - Ju dOCERIA" description="FAQ sobre doces caseiros, encomendas e aulas de culinaria.">
  <section class="section"><div class="container static-page">
    <h1>Perguntas Frequentes</h1>
    <div class="faq-list">
      <details class="faq-item"><summary>Como faco para encomendar?</summary><p>Clique no WhatsApp e fale com a Ju. Seg-Sab 8h-18h.</p></details>
      <details class="faq-item"><summary>Qual o prazo?</summary><p>Festas: 3 dias. Pedidos menores: mesmo dia.</p></details>
      <details class="faq-item"><summary>Entregam em Goiania?</summary><p>Sim! Trindade, Goiania, Anapolis e Itumbiara.</p></details>
      <details class="faq-item"><summary>Os doces sao feitos no dia?</summary><p>Sim, todos produzidos no dia da entrega.</p></details>
      <details class="faq-item"><summary>Como funcionam as aulas?</summary><p>Presenciais em Trindade GO. Turmas pequenas, material incluso.</p></details>
      <details class="faq-item"><summary>Formas de pagamento?</summary><p>Dinheiro, PIX ou cartao na entrega.</p></details>
    </div>
  </div></section>
</MainLayout>
<style>
  .static-page { max-width: 720px; }
  .static-page h1 { margin-bottom: 1.5rem; }
  .faq-list { display: flex; flex-direction: column; gap: 0.5rem; }
  .faq-item { background: var(--color-white); border-radius: var(--radius-md); box-shadow: var(--shadow-sm); overflow: hidden; }
  .faq-item summary { padding: 1rem 1.5rem; cursor: pointer; font-weight: 600; list-style: none; }
  .faq-item summary::after { content: '+'; float: right; color: var(--color-primary); }
  .faq-item[open] summary::after { content: '-'; }
  .faq-item p { padding: 0 1.5rem 1rem; color: var(--color-text-muted); }
</style>""")

# Index pages
write_page(f"{BASE}/aulas", f"""---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Aulas de Culinaria em Trindade GO | Ju dOCERIA" description="Aulas de culinaria em Trindade GO. WhatsApp (62) 99635-8321.">
  <section class="section"><div class="container">
    <span style="font-size:4rem;display:block;text-align:center">&#127859;</span>
    <h1 style="text-align:center">Aulas de Culinaria com a Ju</h1>
    <p style="text-align:center;max-width:600px;margin:0 auto 2rem;color:var(--color-text-muted);font-size:1.1rem">Aprenda a fazer doces caseiros com receitas de familia. Aulas presenciais em Trindade GO.</p>
    <a href="{WA_BASE}Oi%20Ju!%20Quero%20saber%20mais%20sobre%20as%20aulas" target="_blank" rel="noopener" class="btn btn-whatsapp" style="display:block;width:fit-content;margin:0 auto 2rem">Agendar Aula</a>
  </div></section>
  <section class="section section-alt"><div class="container">
    <h2 style="text-align:center;margin-bottom:2rem">Modulos</h2>
    <div class="grid-2">
      <div class="card"><h3>&#127852; Brigadeiro Gourmet</h3><p>Tecnicas, sabores e decoracao.</p></div>
      <div class="card"><h3>&#127874; Bolos Artesanais</h3><p>Massa, recheio e cobertura.</p></div>
      <div class="card"><h3>&#127880; Doces para Festas</h3><p>Montagem e apresentacao.</p></div>
      <div class="card"><h3>&#129472; Tortas Doces</h3><p>Massa crocante e recheios.</p></div>
    </div>
  </div></section>
</MainLayout>
<style>.section-alt{{background:var(--color-surface)}}</style>""")

write_page(f"{BASE}/blog", """---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Blog - Receitas e Dicas | Ju dOCERIA" description="Receitas de doces caseiros e dicas de confeitaria.">
  <section class="section"><div class="container">
    <h1 style="text-align:center;margin-bottom:2rem">Receitas e Dicas</h1>
    <div class="grid-2">
      <a href="/guia/como-fazer-brigadeiro-perfeito/" class="card"><h3>Como Fazer Brigadeiro Perfeito</h3></a>
      <a href="/guia/receita-doce-de-leite-caseiro/" class="card"><h3>Receita de Doce de Leite Caseiro</h3></a>
      <a href="/guia/bolo-caseiro-fofinho/" class="card"><h3>Bolo Caseiro Fofinho</h3></a>
      <a href="/guia/doces-para-festa-quantidades/" class="card"><h3>Doces para Festa: Quantidades</h3></a>
      <a href="/guia/torta-de-limao-facil/" class="card"><h3>Torta de Limao Facil</h3></a>
      <a href="/guia/confeitaria-artesanal-o-que-e/" class="card"><h3>Confeitaria Artesanal</h3></a>
    </div>
  </div></section>
</MainLayout>""")

write_page(f"{BASE}/servicos", """---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Cardapio - Ju dOCERIA Trindade GO" description="Cardapio completo: doces, bolos, tortas, brigadeiros gourmet e aulas.">
  <section class="section"><div class="container">
    <h1 style="text-align:center;margin-bottom:2rem">Nosso Cardapio</h1>
    <div class="grid-3">
      <a href="/servicos/doces-caseiros/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#127856;</span><h3>Doces Caseiros</h3></a>
      <a href="/servicos/bolos-artesanais/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#127874;</span><h3>Bolos Artesanais</h3></a>
      <a href="/servicos/doces-para-festas/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#127880;</span><h3>Doces para Festas</h3></a>
      <a href="/servicos/tortas-doces/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#129472;</span><h3>Tortas</h3></a>
      <a href="/servicos/brigadeiro-gourmet/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#127852;</span><h3>Brigadeiro Gourmet</h3></a>
      <a href="/servicos/cestas-cafe-manha/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#9749;</span><h3>Cestas Cafe</h3></a>
      <a href="/servicos/encomendas-de-doces/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#128230;</span><h3>Encomendas</h3></a>
      <a href="/aulas/" class="card" style="text-align:center"><span style="font-size:2.5rem">&#127859;</span><h3>Aulas de Culinaria</h3></a>
    </div>
  </div></section>
</MainLayout>""")

# Trindade index
bairros_links = "\n".join([f'      <a href="/trindade/{slugify(b)}/" class="card" style="text-align:center"><span>&#128205;</span><h3>{b}</h3></a>' for b in BAIRROS])
write_page(f"{BASE}/trindade", f"""---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Doces Caseiros em Trindade GO | Ju dOCERIA" description="Doces em todos os bairros de Trindade GO. WhatsApp (62) 99635-8321.">
  <section class="section"><div class="container">
    <h1 style="text-align:center">Doces Caseiros em Trindade - GO</h1>
    <p style="text-align:center;color:var(--color-text-muted);margin-bottom:2rem">Atendemos todos os bairros de Trindade.</p>
  </div></section>
  <section class="section section-alt"><div class="container">
    <h2 style="text-align:center;margin-bottom:2rem">Bairros Atendidos</h2>
    <div class="grid-4">
{bairros_links}
    </div>
  </div></section>
</MainLayout>
<style>.section-alt{{background:var(--color-surface)}}</style>""")

# Cidades index
write_page(f"{BASE}/cidades", """---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Cidades Atendidas - Ju dOCERIA" description="Doces caseiros em Trindade, Goiania, Anapolis e Itumbiara GO.">
  <section class="section"><div class="container">
    <h1 style="text-align:center;margin-bottom:2rem">Cidades Atendidas</h1>
    <div class="grid-2">
      <a href="/trindade/" class="card" style="text-align:center"><h3>Trindade</h3><p>Atendimento principal</p></a>
      <a href="/cidades/goiania/" class="card" style="text-align:center"><h3>Goiania</h3><p>Delivery</p></a>
      <a href="/cidades/anapolis/" class="card" style="text-align:center"><h3>Anapolis</h3><p>Sob consulta</p></a>
      <a href="/cidades/itumbiara/" class="card" style="text-align:center"><h3>Itumbiara</h3><p>Sob consulta</p></a>
    </div>
  </div></section>
</MainLayout>""")

# Guia index
write_page(f"{BASE}/guia", """---
import MainLayout from '../layouts/MainLayout.astro';
---
<MainLayout title="Guia de Receitas e Dicas | Ju dOCERIA" description="Guia de receitas caseiras e dicas de confeitaria artesanal.">
  <section class="section"><div class="container">
    <h1 style="text-align:center;margin-bottom:2rem">Guia de Receitas</h1>
    <div class="grid-2">
      <a href="/guia/como-fazer-brigadeiro-perfeito/" class="card"><h3>Brigadeiro Perfeito</h3></a>
      <a href="/guia/receita-doce-de-leite-caseiro/" class="card"><h3>Doce de Leite Caseiro</h3></a>
      <a href="/guia/bolo-caseiro-fofinho/" class="card"><h3>Bolo Caseiro Fofinho</h3></a>
      <a href="/guia/doces-para-festa-quantidades/" class="card"><h3>Quantidades para Festas</h3></a>
      <a href="/guia/torta-de-limao-facil/" class="card"><h3>Torta de Limao</h3></a>
      <a href="/guia/confeitaria-artesanal-o-que-e/" class="card"><h3>Confeitaria Artesanal</h3></a>
    </div>
  </div></section>
</MainLayout>""")

# llms.txt
with open(r"H:\Diego obsidian\agencialocalweb\clients\ju-doceria-trindade\site\public\llms.txt", "w", encoding="utf-8") as f:
    f.write("# Ju dOCERIA\n> Doces caseiros com receita da mae em Trindade, GO\n\n## Servicos\n- Doces caseiros\n- Bolos artesanais\n- Tortas doces\n- Doces para festas\n- Brigadeiro gourmet\n- Aulas de culinaria\n- Cestas de cafe da manha\n\n## Cobertura\n- Trindade GO\n- Goiania GO\n- Anapolis GO\n- Itumbiara GO\n\n## Contato\n- WhatsApp: (62) 99635-8321\n- Email: tomazcristina05@gmail.com\n\n## CNPJ\n- 00.191.210/0001-45\n")

# robots.txt
with open(r"H:\Diego obsidian\agencialocalweb\clients\ju-doceria-trindade\site\public\robots.txt", "w") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: https://judoceria.com.br/sitemap-index.xml\n")

# .gitignore
with open(r"H:\Diego obsidian\agencialocalweb\clients\ju-doceria-trindade\site\.gitignore", "w") as f:
    f.write("node_modules/\ndist/\n.astro/\n.env\n")

print(f"TOTAL PAGES GENERATED: {count}")

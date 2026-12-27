"""Testes ponta a ponta do site Sui Cakes (Playwright + Chrome).

Uso:
  pip install playwright && python3 -m playwright install chromium
  python3 tests/e2e.py                 # usa o Chromium do Playwright
  CHROME=/usr/bin/google-chrome AXE=/caminho/axe.min.js python3 tests/e2e.py

O site é servido por tests/server.py, que aplica os cabeçalhos do vercel.json
(incluindo a Content-Security-Policy). WhatsApp e Supabase são interceptados:
nenhum pedido real é enviado e nada é gravado no banco.
Resultado: tests/results.json e um resumo no terminal. Sai com código 1 se algo reprovar.
"""
import asyncio, json, os, re, sys, threading, urllib.parse
from datetime import date, timedelta
from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from server import serve

PORT = int(os.environ.get("PORT", "8931"))
U = f"http://127.0.0.1:{PORT}"
CHROME = os.environ.get("CHROME")
AXE_PATH = os.environ.get("AXE", "")
KEY = "suicakes-pedido-v6"
R = []  # resultados


def check(id_, name, ok, evidence):
    R.append({"id": id_, "teste": name, "status": "APROVADO" if ok else "REPROVADO", "evidencia": evidence})


async def new_ctx(b, w=390, h=844, bypass=False):
    ctx = await b.new_context(viewport={"width": w, "height": h}, bypass_csp=bypass)
    await ctx.route("https://wa.me/**", lambda r: r.fulfill(status=200, body="ok"))
    await ctx.route("**/rest/v1/**", lambda r: r.fulfill(status=201, body=""))
    return ctx


async def fresh(pg, hash_="#inicio"):
    await pg.goto(U + "/" + hash_)
    await pg.evaluate("localStorage.clear(); localStorage.setItem('suicakes-privacidade','ok')")
    await pg.reload()
    await pg.wait_for_timeout(1500)


async def to_review(pg, prod="bolo", size="M", massa=None, rech_idx=0, nome="Teste", pag="Total"):
    if await pg.locator(f".opt[data-v={prod}]").count():
        await pg.click(f".opt[data-v={prod}]"); await pg.click("#next")
    await pg.click(f".opt[data-v={size}]"); await pg.click("#next")
    if massa: await pg.click(f".ing[data-k=massa][data-v='{massa}']")
    else: await pg.click(".ing[data-k=massa] >> nth=0")
    await pg.click("#next")
    await pg.click(f".ing[data-k=rech] >> nth={rech_idx}"); await pg.click("#next")
    await pg.click("#next")  # detalhes
    if await pg.locator("#drop").count(): await pg.click("#next")  # fotos (se houver)
    mn = await pg.get_attribute("#data", "min")
    await pg.fill("#data", mn)
    await pg.click(".opt[data-v='Retirada']"); await pg.select_option("#hora", "15:00")
    await pg.fill("#nome", nome); await pg.click(f".opt[data-v='{pag}']")
    await pg.click("#next"); await pg.wait_for_timeout(400)


async def message(pg):
    await pg.check("#aceite")
    href = await pg.get_attribute("#send", "href")
    return urllib.parse.unquote(href.split("text=")[1])


def valor(msg):
    m = re.search(r"\*Valor estimado do bolo:\* R\$\s?([\d.]+)", msg)
    return int(m.group(1).replace(".", "")) if m else None


async def main():
    srv = serve(PORT); threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        kw = {"args": ["--no-sandbox"]}
        if CHROME: kw["executable_path"] = CHROME
        b = await p.chromium.launch(**kw)

        # ---------- CSP aplicada e sem violações, console sem erros ----------
        ctx = await new_ctx(b)
        pg = await ctx.new_page(); errs, csp = [], []
        pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
        pg.on("console", lambda m: (csp if "Content Security Policy" in m.text else errs if m.type == "error" else []).append(m.text[:200]))
        resp = await pg.goto(U + "/")
        hdr = await resp.all_headers()
        for v in ["inicio", "galeria", "cardapio", "pedido"]:
            await pg.goto(U + "/#" + v); await pg.wait_for_timeout(2500)
        for t in ["long", "bento", "cup", "caseiro"]:
            await pg.goto(U + "/#cardapio"); await pg.wait_for_timeout(300)
            if await pg.locator(f"#tabs [data-t={t}]").count(): await pg.click(f"#tabs [data-t={t}]"); await pg.wait_for_timeout(300)
        check("SEC-01", "Cabeçalho CSP presente", "content-security-policy" in hdr, hdr.get("content-security-policy", "ausente")[:120])
        check("SEC-02", "Nenhuma violação de CSP nas 4 telas e 5 abas do cardápio", not csp, csp[:5] or "0 violações")
        check("QA-01", "Console sem erros JavaScript", not errs, errs[:5] or "0 erros")
        for k in ["x-frame-options", "permissions-policy", "x-content-type-options", "referrer-policy", "cross-origin-opener-policy"]:
            check("SEC-H-" + k, f"Cabeçalho {k}", k in hdr, hdr.get(k, "ausente"))
        await ctx.close()

        # ---------- Fluxos de pedido e preços ----------
        ctx = await new_ctx(b); pg = await ctx.new_page()
        await fresh(pg); await pg.locator("a[data-cupom]").first.click(); await pg.wait_for_timeout(500)
        await to_review(pg, massa="Black"); mA = await message(pg)
        await fresh(pg); await pg.locator(".hero3 a[data-start]").first.click(); await pg.wait_for_timeout(500)
        await to_review(pg, massa="Black", pag="50% + 50%"); mB = await message(pg)
        await fresh(pg); await pg.locator(".hero3 a[data-start]").first.click(); await pg.wait_for_timeout(500)
        await to_review(pg, massa="Baunilha"); mC = await message(pg)
        await fresh(pg); await pg.locator("a[data-cupom]").first.click(); await pg.wait_for_timeout(400)
        await pg.goto(U + "/#inicio"); await pg.wait_for_timeout(500)
        await pg.locator(".hero3 a[data-start]").first.click(); await pg.wait_for_timeout(500)
        await to_review(pg, massa="Baunilha"); mD = await message(pg)
        vA, vB, vC = valor(mA), valor(mB), valor(mC)
        check("FUN-01", "Massa Black soma R$ 20 (mesmo tamanho e recheio)", vB is not None and vC is not None and vB - vC == 20, f"Black {vB} · Baunilha {vC}")
        check("FUN-02", "Desconto de 5% só pelo botão 5% OFF", "*Cupom:*" in mA and vA == vB - int(vB * 0.05 + 0.5) and "*Cupom:*" not in mB,
              f"com botão: {vA} (cheio {vB}); sem botão: cupom={'*Cupom:*' in mB}")
        check("FUN-03", "Desconto some ao começar por outro botão", "*Cupom:*" not in mD, "cupom na mensagem: " + str("*Cupom:*" in mD))
        check("FUN-04", "Mensagem marca o valor como estimativa sujeita à confirmação", "sujeito à confirmação da Sueli" in mB,
              [l for l in mB.split("\n") if "Valor" in l])
        check("FUN-07", "Mensagem: 50% na retirada", "50% na encomenda e 50% na retirada" in mB and "na entrega" not in mB,
              [l for l in mB.split("\n") if "Pagamento" in l])
        await fresh(pg, "#pedido"); await pg.click(".opt[data-v=bento]"); await pg.click("#next"); await pg.wait_for_timeout(200)
        if await pg.locator(".ing[data-k=massa]").count() == 0:
            await pg.click(".opt >> nth=0"); await pg.click("#next"); await pg.wait_for_timeout(200)
        bm = [await x.inner_text() for x in await pg.query_selector_all(".ing[data-k=massa]")]
        check("FUN-05", "Bentô sem Bem casado e com Massa branca", not any("casado" in x.lower() for x in bm) and any("branca" in x.lower() for x in bm), [x.split("\n")[0] for x in bm])

        # datas
        await fresh(pg, "#pedido"); await pg.click(".opt[data-v=bolo]"); await pg.click("#next")
        await pg.click(".opt[data-v=M]"); await pg.click("#next"); await pg.click(".ing[data-k=massa] >> nth=0"); await pg.click("#next")
        await pg.click(".ing[data-k=rech] >> nth=0"); await pg.click("#next"); await pg.click("#next")
        if await pg.locator("#drop").count(): await pg.click("#next")
        mn, mx = await pg.get_attribute("#data", "min"), await pg.get_attribute("#data", "max")
        await pg.click(".opt[data-v='Retirada']"); await pg.select_option("#hora", "15:00"); await pg.fill("#nome", "Teste"); await pg.click(".opt[data-v=Total]")
        res = {}
        for lbl, d in [("ontem", (date.today() - timedelta(days=1)).isoformat()), ("min", mn),
                       ("max+1", (date.fromisoformat(mx) + timedelta(days=1)).isoformat()), ("max", mx)]:
            await pg.fill("#data", d); await pg.wait_for_timeout(250)
            res[lbl] = not await pg.locator("#next").is_disabled()
        check("FUN-06", "Data: bloqueia passado e além do limite, aceita mínimo e máximo",
              res == {"ontem": False, "min": True, "max+1": False, "max": True}, {"min": mn, "max": mx, "botão liberado": res})

        # limites de campo
        lens = {"nome (tela)": await pg.evaluate("document.getElementById('nome').maxLength")}
        src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")).read()
        for campo, n in [("end", 160), ("desc", 600)]:
            lens[campo + " (código)"] = src.count(f'id="{campo}" data-f="{campo}"') > 0 and all(f'maxlength="{n}"' in src for _ in [0])
        check("SEC-03", "Campos com limite de tamanho (maxlength)", lens["nome (tela)"] == 80 and all(v is True for k, v in lens.items() if "código" in k), lens)

        # XSS digitado
        await fresh(pg, "#pedido"); await to_review(pg, nome='<img src=x onerror="window.__x=1">')
        check("SEC-04", "Nome com código HTML não executa", not await pg.evaluate("window.__x===1"), "window.__x indefinido")

        # estado adulterado
        st = json.loads(await pg.evaluate(f"localStorage.getItem('{KEY}')"))
        st.update({"size": "XXL", "massa": '<img src=x onerror="window.__y=1">', "rech": "Inexistente", "nome": "a" * 5000,
                   "data": "1999-01-01", "i": 99, "cupom": "GRATIS100", "pag": "Fiado"})
        await pg.evaluate(f"localStorage.setItem('{KEY}', {json.dumps(json.dumps(st))})")
        await pg.reload(); await pg.wait_for_timeout(1200); await pg.goto(U + "/#pedido"); await pg.wait_for_timeout(800)
        st2 = json.loads(await pg.evaluate(f"localStorage.getItem('{KEY}')") or "{}")
        ok = (not await pg.evaluate("window.__y===1") and st2.get("size") != "XXL" and st2.get("rech") != "Inexistente"
              and len(st2.get("nome", "")) <= 80 and st2.get("data") != "1999-01-01" and st2.get("cupom") in ("", None) and st2.get("pag") != "Fiado")
        check("SEC-05", "Rascunho adulterado no navegador é descartado", ok,
              {k: (st2.get(k)[:20] if isinstance(st2.get(k), str) else st2.get(k)) for k in ["size", "massa", "rech", "nome", "data", "cupom", "pag", "i"]})

        # nenhum campo de link e nenhuma chamada de rede ao enviar
        await fresh(pg, "#pedido"); reqs = []
        pg.on("request", lambda r: reqs.append(r.url) if not r.url.startswith(U) and not r.url.startswith("data:") and not r.url.startswith("blob:") else None)
        links = 0
        await pg.click(".opt[data-v=bolo]"); await pg.click("#next"); await pg.click(".opt[data-v=M]"); await pg.click("#next")
        await pg.click(".ing[data-k=massa] >> nth=0"); await pg.click("#next"); await pg.click(".ing[data-k=rech] >> nth=0"); await pg.click("#next")
        links += await pg.locator("#link").count(); await pg.click("#next")
        if await pg.locator("#drop").count(): links += await pg.locator("#link").count(); await pg.click("#next")
        check("FUN-08", "Sem campo de link de referência", links == 0, f"campos #link encontrados: {links}")

        # tela final: botão copiar
        await fresh(pg, "#pedido"); await to_review(pg); await pg.check("#aceite")
        pop = asyncio.ensure_future(ctx.wait_for_event("page", timeout=4000))
        await pg.click("#send"); await pg.wait_for_timeout(800)
        try: await (await pop).close()
        except Exception: pass
        done = await pg.inner_text("#done") if await pg.locator("#done").count() else ""
        check("PRIV-02", "Enviar o pedido não grava nada fora: só abre o WhatsApp", all("wa.me" in u for u in reqs), reqs or "nenhuma requisição externa")
        check("UX-01", "Após enviar: aviso de confirmação e opção de copiar o pedido",
              "Copiar o pedido" in done and "confirmado depois da resposta" in done, done[:160])
        await ctx.close()

        # ---------- Privacidade: aviso e escolha ----------
        ctx = await new_ctx(b); pg = await ctx.new_page()
        await pg.goto(U + "/#inicio"); await pg.wait_for_timeout(1800)
        vis = await pg.locator("#pv").is_visible()
        await pg.click("[data-pv=nao]"); await pg.wait_for_timeout(200)
        await pg.goto(U + "/#pedido"); await pg.wait_for_timeout(500)
        await pg.click(".opt[data-v=bolo]"); await pg.click("#next"); await pg.wait_for_timeout(300)
        draft_nao = await pg.evaluate(f"localStorage.getItem('{KEY}')")
        await pg.goto(U + "/#inicio"); await pg.wait_for_timeout(1500)
        vis2 = await pg.locator("#pv").is_visible()
        await pg.click("[data-pv=abrir]"); await pg.wait_for_timeout(200); vis3 = await pg.locator("#pv").is_visible()
        await pg.click("[data-pv=ok]"); await pg.wait_for_timeout(300)
        draft_ok = await pg.evaluate(f"localStorage.getItem('{KEY}')")
        check("PRIV-03", "Aviso de privacidade aparece na 1ª visita e respeita a escolha",
              vis and draft_nao is None and not vis2 and vis3 and draft_ok is not None,
              {"aparece na 1ª visita": vis, "rascunho após 'Não guardar'": draft_nao, "reaparece sozinho": vis2, "reabre pelo rodapé": vis3, "rascunho após 'Aceitar'": bool(draft_ok)})
        await ctx.close()

        # ---------- Menu: Informações leva às condições ----------
        ctx = await new_ctx(b); pg = await ctx.new_page(); await fresh(pg)
        await pg.click("button[aria-label*='enu' i]"); await pg.wait_for_timeout(500)
        await pg.get_by_role("link", name="Informações").click(); await pg.wait_for_timeout(800)
        check("UX-03", "Menu: Informações abre Condições de encomenda", pg.url.rstrip("/").endswith("/condicoes"), pg.url)
        await ctx.close()
        ctx = await new_ctx(b, 1366, 900); pg = await ctx.new_page(); await fresh(pg)
        mob = ["Início", "Galeria", "Cardápio", "Informações"]
        desk = [x.strip() for x in await pg.locator("nav.nav a").all_inner_texts()]
        await pg.locator("nav.nav a", has_text="Informações").click(); await pg.wait_for_timeout(800)
        check("UX-04", "Menu desktop tem as mesmas seções do menu do celular", desk == mob and pg.url.rstrip("/").endswith("/condicoes"), {"desktop": desk, "abriu": pg.url})
        await ctx.close()

        # ---------- Alergênicos e textos ----------
        ctx = await new_ctx(b); pg = await ctx.new_page()
        await fresh(pg, "#cardapio"); await pg.wait_for_timeout(600)
        leg = await pg.inner_text("#alergenicos")
        chips = await pg.evaluate("[...document.querySelectorAll('#p-bolo .vcard')].filter(c=>c.querySelector('.algs')).map(c=>c.querySelector('.vnm').textContent+': '+c.querySelector('.algs').innerText.replace(/\\n/g,' '))")
        mc = await pg.evaluate("[...document.querySelectorAll('#p-bolo .vcard')].find(c=>c.querySelector('.vnm').textContent==='Maracujá & chocolate')?.querySelector('.vds')?.textContent")
        check("FUN-09", "Cardápio mostra alergênicos (legenda e recheios marcados)",
              all(x in leg for x in ["Glúten", "Leite", "Ovos", "Oleaginosas", "Soja", "amendoim"]) and any("nozes" in c for c in chips), chips)
        check("FUN-10", "Maracujá & chocolate sem menção a massa black", mc is not None and "black" not in mc.lower(), mc)
        await fresh(pg, "#pedido"); await pg.click(".opt[data-v=bolo]"); await pg.click("#next"); await pg.click(".opt[data-v=M]"); await pg.click("#next")
        await pg.click(".ing[data-k=massa] >> nth=0"); await pg.click("#next")
        await pg.click(".ing[data-k=rech][data-v='Ninho & Nutella']"); await pg.click("#next"); await pg.click("#next")
        if await pg.locator("#drop").count(): await pg.click("#next")
        await pg.fill("#data", await pg.get_attribute("#data", "min")); await pg.click(".opt[data-v='Retirada']"); await pg.select_option("#hora", "15:00")
        await pg.fill("#nome", "Teste"); await pg.click(".opt[data-v=Total]"); await pg.click("#next"); await pg.wait_for_timeout(300)
        terms = await pg.inner_text(".terms"); m = await message(pg)
        check("FUN-11", "Mensagem e resumo trazem alergênicos, Pix/cartão/dinheiro e regra de cancelamento",
              "avelã e soja" in m and "Pix, cartão ou dinheiro" in terms and "8 dias ou mais" in terms and "política de privacidade" in terms,
              [l for l in m.split("\n") if "Alerg" in l])
        await fresh(pg, "#inicio"); home = await pg.inner_text("#combinados")
        check("FUN-12", "Página inicial: formas de pagamento e cancelamento por faixas",
              "Pix, cartão e dinheiro" in home and "8 dias ou mais antes" in home and "2 dias ou menos" in home, "ok" if "Pix" in home else home[:200])
        await ctx.close()

        # ---------- Responsivo: sem rolagem horizontal ----------
        bad = []
        for w in [320, 360, 390, 768, 1024, 1366, 1920]:
            ctx = await new_ctx(b, w, 900); pg = await ctx.new_page()
            for v in ["inicio", "galeria", "cardapio", "pedido"]:
                await pg.goto(U + "/#" + v); await pg.wait_for_timeout(900)
                ov = await pg.evaluate("document.documentElement.scrollWidth - innerWidth")
                if ov > 0: bad.append(f"{w}px {v}: +{ov}px")
            for path in ["/privacidade", "/condicoes", "/pagina-x"]:
                await pg.goto(U + path); await pg.wait_for_timeout(200)
                ov = await pg.evaluate("document.documentElement.scrollWidth - innerWidth")
                if ov > 0: bad.append(f"{w}px {path}: +{ov}px")
            await ctx.close()
        check("UX-02", "Sem rolagem horizontal de 320 a 1920 px (6 telas x 7 larguras)", not bad, bad or "0 ocorrências")

        # ---------- Páginas, 404, robots, sitemap ----------
        ctx = await new_ctx(b); pg = await ctx.new_page(); st = {}
        for path in ["/privacidade", "/condicoes", "/robots.txt", "/sitemap.xml", "/og.jpg", "/fonts/jost.woff2", "/pagina-que-nao-existe"]:
            r = await ctx.request.get(U + path); st[path] = r.status
        check("SEO-01", "Páginas novas respondem e endereço inexistente dá 404",
              all(v == 200 for k, v in st.items() if k != "/pagina-que-nao-existe") and st["/pagina-que-nao-existe"] == 404, st)
        await pg.goto(U + "/"); meta = await pg.evaluate("""({t:document.title,d:document.querySelector('meta[name=description]')?.content,
            c:document.querySelector('link[rel=canonical]')?.href,og:document.querySelector('meta[property="og:image"]')?.content,
            ld:!!document.querySelector('script[type="application/ld+json"]'),h1:document.querySelectorAll('h1').length,
            ext:[...document.querySelectorAll('link[href^=http],script[src^=http]')].map(e=>e.href||e.src).filter(u=>!u.includes('127.0.0.1')&&!u.includes('sui-cakes.vercel.app')&&!u.includes('suicakes.com.br'))})""")
        check("SEO-02", "Título, descrição, canonical, Open Graph e dados estruturados", all([meta["t"], meta["d"], meta["c"], meta["og"], meta["ld"]]), meta)
        check("PRIV-01", "Nenhum recurso externo carregado (fontes locais, sem rastreadores)", not meta["ext"], meta["ext"] or "nenhum")
        await ctx.close()

        # ---------- Acessibilidade (axe-core) ----------
        if AXE_PATH and os.path.exists(AXE_PATH):
            axe = open(AXE_PATH).read(); found = []
            for w, h in [(1440, 900), (390, 844)]:
                ctx = await new_ctx(b, w, h, bypass=True); pg = await ctx.new_page()
                for target in ["/#inicio", "/#galeria", "/#cardapio", "/#pedido", "/privacidade", "/condicoes", "/pagina-x"]:
                    await pg.goto(U + target); await pg.wait_for_timeout(2500 if "#" in target else 300)
                    await pg.add_script_tag(content=axe)
                    v = await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa']}).then(r=>r.violations.map(v=>v.id+'('+v.nodes.length+')'))")
                    if v: found.append(f"{w} {target}: {v}")
                await ctx.close()
            check("A11Y-01", "axe-core WCAG 2.1 A/AA sem violações (7 telas x 2 larguras)", not found, found or "0 violações")
        else:
            R.append({"id": "A11Y-01", "teste": "axe-core", "status": "NÃO VERIFICADO", "evidencia": "defina AXE=caminho/axe.min.js"})
        await b.close()
    srv.shutdown()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    json.dump(R, open(out, "w"), ensure_ascii=False, indent=2)
    for r in R: print(f"{r['status']:<14} {r['id']:<28} {r['teste']}")
    falhas = [r for r in R if r["status"] == "REPROVADO"]
    print(f"\n{len(R) - len(falhas)}/{len(R)} aprovados")
    sys.exit(1 if falhas else 0)

asyncio.run(main())

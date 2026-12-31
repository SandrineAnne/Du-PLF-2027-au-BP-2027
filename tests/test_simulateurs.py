#!/usr/bin/env python3
"""À relancer après toute modification des simulateurs :  python3 tests/test_simulateurs.py

Il faut Playwright (pip install playwright ; playwright install chromium). Tout se passe sur des copies, sans internet.
Une règle, un essai :
  1. chaque page s'ouvre sans erreur, sans appeler l'extérieur, et le navigateur le lui interdit ;
  2. toutes les collectivités se calculent, sans valeur aberrante ;
  3. les totaux nationaux sont ceux de tests/reference.json : un chiffre ne change pas en silence ;
  4. un fichier abîmé donne un message clair, un bon classeur s'ouvre, un texte piégé ne s'exécute pas ;
  5. une mémoire de navigateur abîmée n'empêche pas l'outil de s'ouvrir ;
  6. la page tient sur un téléphone ;
  7. les règles de la loi sont respectées, mesure par mesure (articles 108, 174 et 177), et la CNRACL d'un budget annexe vient de ses comptes.
Ces essais disent que l'outil tient debout et que ses chiffres ne bougent pas tout seuls. Ils ne disent pas que
l'estimation est juste : cela reste une lecture humaine du texte et des données.
"""
import io, json, pathlib, re, sys, tempfile, zipfile
from playwright.sync_api import TimeoutError as TropLong, sync_playwright

RACINE = pathlib.Path(__file__).resolve().parent.parent
REF = json.loads((RACINE / 'tests/reference.json').read_text(encoding='utf-8'))
T = pathlib.Path(tempfile.mkdtemp(prefix='essai_plf_'))
PAGES = {'departements.html': 'window.__essai={codes:Object.keys(DEPS),calcule:function(c){loadDep(c,{chosen:true});return totals();},cpeb:function(c){loadDep(c,{chosen:true});return {v:-state.p.cpeb.rrf*state.p.cpeb.taux/100,taux:state.p.cpeb.taux,dec:cur.D.dec};}};',
         'communes-intercommunalites.html': 'window.__essai={IDX:IDX,ent:ent,mesures:mesures,calcule:function(c){return effortOf(ent(c));}};'}
FIN = '})();\n</script>'
PIEGE = '<img src=x onerror="window.__PIEGE=1">'
echecs = []


def verifie(quoi, vrai, vu=''):
    print(('ok     ' if vrai else 'ÉCHEC  ') + quoi + ('' if vrai else f'  (obtenu : {vu})'), flush=True)
    if not vrai:
        echecs.append(quoi)


def classeur(lignes):
    """Un petit .xlsx, écrit ici pour ne dépendre d'aucune bibliothèque."""
    def case(v):
        if isinstance(v, (int, float)):
            return f'<c><v>{v}</v></c>'
        return '<c t="inlineStr"><is><t>' + v.replace('&', '&amp;').replace('<', '&lt;') + '</t></is></c>'
    b, ns = io.BytesIO(), 'http://schemas.openxmlformats.org/'
    with zipfile.ZipFile(b, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', f'<Types xmlns="{ns}package/2006/content-types"/>')
        z.writestr('xl/workbook.xml', f'<workbook xmlns="{ns}spreadsheetml/2006/main" xmlns:r="{ns}officeDocument/2006/relationships"><sheets><sheet name="BP" sheetId="1" r:id="rId1"/></sheets></workbook>')
        z.writestr('xl/_rels/workbook.xml.rels', f'<Relationships xmlns="{ns}package/2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>')
        z.writestr('xl/worksheets/sheet1.xml', f'<worksheet xmlns="{ns}spreadsheetml/2006/main"><sheetData>' + ''.join('<row>' + ''.join(map(case, r)) + '</row>' for r in lignes) + '</sheetData></worksheet>')
    return b.getvalue()


BON = classeur([['Chapitre', 'Libellé', 'BP 2026'], ['011', 'Charges ' + PIEGE, 100000], ['012', 'Personnel', 900000]])
FICHIERS = {'abime.xlsx': BON[:len(BON) // 2], 'texte.xlsx': 'ceci n’est pas un classeur'.encode(), 'vide.xlsx': b''}


def fichier(nom, contenu):
    return {'name': nom, 'mimeType': 'application/octet-stream', 'buffer': contenu}


def essayer(b, nom, crochet):
    source = (RACINE / nom).read_text(encoding='utf-8')
    assert source.count(FIN) >= 1, f'{nom} : fin du programme introuvable'
    i = source.rindex(FIN)
    copie = T / nom
    copie.write_text(source[:i] + crochet + source[i:], encoding='utf-8')
    c = b.new_context(viewport={'width': 1360, 'height': 850}, locale='fr-FR')
    erreurs, dehors = [], []

    def ouvrir():
        p = c.new_page()
        p.on('pageerror', lambda e: erreurs.append(str(e)[:160]))
        p.on('request', lambda r: dehors.append(r.url[:120]) if not r.url.startswith(('file:', 'data:', 'blob:')) else None)
        p.goto(copie.as_uri())
        try:
            p.wait_for_function('window.__essai', timeout=10000)
        except TropLong:
            erreurs.append('la page ne démarre pas')
        p.wait_for_timeout(500)
        return p

    p = ouvrir()
    verifie(f'{nom} : ouverture sans erreur', not erreurs, erreurs[:2])
    verifie(f'{nom} : aucun appel vers l’extérieur', not dehors, dehors[:2])
    verifie(f'{nom} : le navigateur interdit tout envoi', "connect-src 'none'" in source.split('</head>')[0])

    if nom.startswith('dep'):
        r = p.evaluate("""()=>{const o={n:0,s:0,mal:[]};__essai.codes.forEach(c=>{try{const t=__essai.calcule(c);if(isFinite(t.T)){o.n++;o.s+=t.T}else o.mal.push(c)}catch(e){o.mal.push(c+' '+e)}});return {departements:o}}""")
    else:
        r = p.evaluate("""()=>{const v=()=>({n:0,s:0,mal:[]}),o={C:v(),E:v()};for(const c in __essai.IDX){const g=o[__essai.IDX[c][0]];try{const t=__essai.calcule(c);if(isFinite(t.T)){g.n++;g.s+=t.T}else g.mal.push(c)}catch(e){g.mal.push(c+' '+e)}}return {communes:o.C,intercommunalites:o.E}}""")
    for quoi, o in r.items():
        attendu = REF[quoi]
        verifie(f'{quoi} : {attendu["nombre"]} calculées, aucune valeur aberrante', o['n'] == attendu['nombre'] and not o['mal'], (o['n'], o['mal'][:4]))
        ecart = abs(o['s'] - attendu['effort']) / abs(attendu['effort']) * 100
        verifie(f'{quoi} : effort national de {attendu["effort"]} M€, comme la référence du {REF["date"]}', ecart <= REF['ecart_tolere_pourcent'], round(o['s'], 1))
    verifie(f'{nom} : calculer toutes les collectivités ne provoque aucune erreur', not erreurs, erreurs[:2])
    X = REF['regles']
    proche = lambda vu, attendu: abs(vu - attendu) <= max(.1, attendu * .002)
    if nom.startswith('dep'):
        d = p.evaluate("()=>__essai.codes.map(c=>Object.assign({c:c},__essai.cpeb(c)))")
        verifie('article 177 : aucun département au-dessus de 2 %, aucun prélèvement du 7e au 10e décile', all(x['taux'] <= 2 and (x['dec'] < 7 or x['v'] == 0) for x in d), [x for x in d if x['taux'] > 2][:2])
        verifie(f"article 177 : {X['cpeb_departements']} M€ pour les départements", proche(-sum(x['v'] for x in d), X['cpeb_departements']), round(sum(x['v'] for x in d), 1))
    else:
        d = p.evaluate('''()=>{const s={ce:0,tv:0,an:0,di:0,mal:[]};for(const c in __essai.IDX){const e=__essai.ent(c),b=e.bpa,E=e.t==='E',M={};__essai.mesures(e,'bp').forEach(m=>M[m.id]=m.v);
          const cn=L=>__essai.mesures(e,L).filter(m=>m.id==='cnracl')[0].v;if(E){s.ce+=M.cpeb;s.di+=M.dilico}s.tv+=M.tva;s.an+=cn('ba');
          if(Math.abs(cn('cons')-cn('bp')-cn('ba'))>1e-9)s.mal.push(c+' cnracl');if(Math.abs(M.tva-b.tva25*.021)>1e-9)s.mal.push(c+' tva');
          if(e.dg&&Math.abs(M.dilico-(.18*e.dg.p1+.12*e.dg.p2))>1e-9)s.mal.push(c+' dilico');if(b.rrf>1&&M.cpeb/b.rrf>(E?.0201:.0305))s.mal.push(c+' cpeb '+(M.cpeb/b.rrf));}return s}''')
        verifie('articles 108, 174 et 177, CNRACL par budget : la règle tient pour chaque collectivité', not d['mal'], d['mal'][:4])
        for cle, nomcle in (('ce', 'cpeb_intercommunalites'), ('tv', 'tva_bloc_communal'), ('an', 'cnracl_annexes'), ('di', 'dilico_intercommunalites')):
            verifie(f'{nomcle} : {X[nomcle]} M€', proche(d[cle], X[nomcle]), round(d[cle], 2))
    p.close()

    for f, contenu in FICHIERS.items():
        erreurs.clear()
        p = ouvrir()
        p.set_input_files('#pgFile', fichier(f, contenu))
        p.wait_for_timeout(500)
        dit = p.evaluate("(()=>{const t=document.querySelector('#toast');return t&&!t.hidden?t.innerText.trim():''})()")
        verifie(f'{nom} : {f} donne un message', bool(dit) and not erreurs, dit or erreurs[:1] or 'silence')
        p.close()
    p = ouvrir()
    p.set_input_files('#pgFile', fichier('bon.xlsx', BON))
    p.wait_for_timeout(700)
    verifie(f'{nom} : un bon classeur ouvre le choix des colonnes', p.query_selector('#pgImpHdr') is not None)
    verifie(f'{nom} : un texte piégé dans le classeur ne s’exécute pas', not p.evaluate('window.__PIEGE||0'))
    p.close()

    p = ouvrir()
    if nom.startswith('dep'):
        p.evaluate("__essai.calcule('45')")
    cles = sorted(set(re.findall(r"'((?:kit-)?plf2027[\w-]*)'", source)))
    for mal in ('{"a":', 'null', '[]', '42', '"texte"'):
        erreurs.clear()
        p.evaluate('([k,v])=>k.forEach(x=>localStorage.setItem(x,v))', [cles, mal])
        q = ouvrir()
        verifie(f'{nom} : s’ouvre avec une mémoire abîmée ({mal})', not erreurs and q.evaluate('document.body.innerText.length') > 1000, erreurs[:1])
        q.close()
    c.close()

    c = b.new_context(viewport={'width': 360, 'height': 740})
    p = c.new_page()
    p.goto(copie.as_uri())
    p.wait_for_timeout(700)
    large = p.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
    verifie(f'{nom} : tient sur un écran de téléphone', large <= 0, f'{large} px de trop')
    c.close()


with sync_playwright() as pw:
    navigateur = pw.chromium.launch()
    for page, crochet in PAGES.items():
        essayer(navigateur, page, crochet)
    navigateur.close()
print('\nRÉSULTAT : ' + ('tout est bon' if not echecs else f'{len(echecs)} échec(s)'))
sys.exit(1 if echecs else 0)

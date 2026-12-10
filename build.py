#!/usr/bin/env python3
"""Builds the support and privacy pages of PBucks: Portuguese at the root, English in en/.

    python3 Site/build.py

The site is published by the public repository alycwb/pbucks-site (GitHub Pages):
copy this folder to a clone of it and push.
"""
import os

SITE = 'https://alycwb.github.io/pbucks-site/'
MAIL = 'pbucks@alysoft.com.br'
APPLE = 'https://www.apple.com/legal/privacy/'
ICLOUD = 'https://support.apple.com/102651'

T = {}

T['pt'] = dict(
    html='pt-BR', other='en', other_name='English', base='', root='',
    s_title='PBucks — Suporte',
    s_desc='PBucks: missões e prêmios para a família, no iPhone, iPad, Mac e Apple TV. Como funciona, ajuda, perguntas e contato.',
    og_title='PBucks — missões que viram prêmios',
    og_desc='Os responsáveis criam missões e prêmios, as crianças cumprem, ganham PBucks e trocam pelo que combinaram.',
    tag='Missões que viram prêmios.',
    tag2='Para a família toda, no iPhone, iPad, Mac e Apple TV',
    how='Como funciona', help='Ajuda e perguntas', help_short='Ajuda', contact='Contato',
    h_intro='A rotina da casa virou jogo',
    intro='No PBucks, os responsáveis criam missões (arrumar a cama, ler, fazer a lição) e prêmios (um sorvete, um passeio, mais tempo de tela). As crianças marcam o que fizeram, os responsáveis aprovam e cada missão aprovada rende PBucks para trocar na loja da família.',
    cards=[
        ('obj-check', 'Missões do seu jeito', 'Todo dia, toda semana ou todo mês, com o valor que você escolher, para uma criança ou para todas. Dá para lembrar a criança no horário combinado.'),
        ('obj-gift', 'Prêmios da família', 'Quem monta a loja são os responsáveis: cada prêmio tem um preço em PBucks e pode levar uma foto. A criança pede o resgate e você libera.'),
        ('obj-trophy', 'Evolução de verdade', 'Dias seguidos, níveis, gráficos da semana e as missões campeãs de cada criança, para ver o hábito crescer.'),
        ('obj-lock', 'Sem conta e sem servidor', 'Não tem cadastro nem senha. Tudo fica no iCloud da própria família e só entra quem recebe um convite.'),
    ],
    alts=['As missões de hoje no iPhone da criança', 'O responsável aprova as missões feitas', 'A loja de prêmios da família', 'O placar da família na Apple TV'],
    steps=[
        ('Crie a família.', 'Abra o PBucks no aparelho de um responsável, diga como as crianças chamam você e dê um nome à família.'),
        ('Convide as pessoas.', 'Em Família, adicione cada criança e os outros responsáveis. Cada pessoa recebe um convite (link ou código QR) e abre no próprio aparelho.'),
        ('Monte as missões e os prêmios.', 'Escolha o que vale PBucks e quanto, e o que dá para trocar na loja.'),
        ('A criança marca, você aprova.', 'A criança toca em "Fiz!". Você recebe um aviso, aprova (ou não) e os PBucks caem no cofre dela.'),
        ('Hora do prêmio.', 'Com PBucks suficientes, a criança pede o resgate na loja. Você libera quando entregar o prêmio.'),
    ],
    blocks=[
        ('Responsável', 'Cria missões e prêmios, aprova, dá bônus e acompanha a evolução.'),
        ('Criança', 'Vê as missões do dia, marca o que fez, junta PBucks e escolhe prêmios.'),
        ('Apple TV', 'Mostra o placar da família na sala. Só mostra: ninguém aprova nem muda nada por lá.'),
    ],
    help_sub='O que mais perguntam sobre o PBucks.',
    faq=[
        ('Preciso criar uma conta?', '<p>Não. O PBucks usa o iCloud do aparelho para guardar e sincronizar a família. Basta estar com a Conta Apple conectada em Ajustes e com o iCloud ligado.</p>'),
        ('Cada pessoa precisa do próprio aparelho?', '<p>Sim. Cada responsável e cada criança usa o PBucks em um aparelho com a própria Conta Apple (a da criança pode ser a conta infantil do Compartilhamento Familiar). É assim que o app sabe quem é quem.</p>'),
        ('Como convido alguém para a família?', '<p>Em <b>Família</b>, adicione a pessoa e envie o convite: um link (por mensagem ou e-mail) ou um código QR para ler com a câmera. Cada convite vale uma vez. Se ele se perder, é só gerar outro.</p>'),
        ('O convite abriu, mas a pessoa não entrou.', '<p>Confira se o PBucks está instalado no aparelho dela e se ela está com a Conta Apple conectada. Depois gere um convite novo em <b>Família</b> e peça para abrir de novo.</p>'),
        ('Como coloco o placar na Apple TV?', '<p>Instale o PBucks na Apple TV e use nela a mesma Conta Apple de alguém da família. O placar aparece sozinho e troca de página a cada poucos segundos; as setas do controle também trocam.</p>'),
        ('PBucks é dinheiro de verdade?', '<p>Não. PBucks são pontos da família, sem valor em dinheiro. Quem decide o que eles compram são os responsáveis, na loja de prêmios.</p>'),
        ('Não recebo os avisos.', '<p>Veja em Ajustes &gt; Notificações se o PBucks tem permissão. Os avisos chegam pelo iCloud, então o aparelho precisa estar conectado à internet.</p>'),
        ('Aprovei uma missão sem querer. E agora?', '<p>Dê um ajuste na página da criança: um bônus ou um desconto, com o motivo. O valor entra no histórico dela.</p>'),
        ('Posso ter mais de um responsável?', '<p>Pode. Convide os outros responsáveis em <b>Família</b>. Todos veem as mesmas missões e podem aprovar.</p>'),
        ('Como apago os dados da família?', '<p>Quem criou a família pode apagá-la em <b>Família &gt; Família e ajustes</b>: isso remove tudo do iCloud, para todos. Quem foi convidado pode sair da família no mesmo lugar.</p>'),
        ('Quanto custa?', '<p>O PBucks é gratuito, sem anúncios e sem compras dentro do app.</p>'),
        ('Algo não está funcionando.', '<p>Feche o PBucks e abra de novo, com internet. Se continuar, escreva para nós com o modelo do aparelho e a versão do sistema. Lemos todas as mensagens.</p>'),
    ],
    talk_h='Fale com a gente', talk_p='Dúvidas, ideias ou um problema que escapou? Vamos gostar de saber.', subject='Suporte PBucks',
    foot='PBucks para iPhone, iPad, Mac e Apple TV', privacy='Política de Privacidade', support='Suporte',
    p_title='PBucks — Política de Privacidade',
    p_desc='Política de Privacidade do PBucks (iPhone, iPad, Mac e Apple TV). A Alysoft não coleta dados pessoais.',
    pill='✓ Nenhum dado coletado pela Alysoft', p_h1='Política de Privacidade', p_date='Em vigor desde 10 de dezembro de 2026',
    p_intro='O PBucks ("o app") é um aplicativo de missões e prêmios para famílias, feito pela Alysoft para iPhone, iPad, Mac e Apple TV. Em resumo: <b>a Alysoft não coleta, não recebe, não vende e não compartilha nenhum dado pessoal.</b> O app não tem servidor próprio: o que a família registra fica no iCloud da própria família.',
    p_secs=[
        ('O que a família registra no app', 'Para funcionar, o app guarda o que os responsáveis e as crianças digitam: o nome da família, o nome ou apelido de cada pessoa, o avatar escolhido, o ano de nascimento das crianças, as missões e os prêmios (inclusive uma foto, se você escolher uma), o que cada criança fez, os PBucks ganhos e gastos, as mensagens trocadas nos pedidos de resgate e, se você enviar um convite por e-mail pelo app, o endereço digitado.'),
        ('Onde isso fica', 'Esses dados ficam <b>no aparelho e no iCloud de quem criou a família</b>, em uma área privada do iCloud (CloudKit, serviço da Apple), e são sincronizados apenas com as pessoas que a família convidou. <b>A Alysoft não tem acesso a essa área</b> e não consegue ver, copiar nem recuperar esses dados. O tratamento feito pela Apple está descrito na <a href="{apple}" rel="noopener">Política de Privacidade da Apple</a> e na <a href="{icloud}" rel="noopener">visão geral de segurança do iCloud</a>.'),
        ('Quem vê os dados da família', 'Só quem faz parte da família: os responsáveis e as crianças que aceitaram um convite. Cada convite vale uma única vez. A Apple TV mostra o placar apenas quando usa a Conta Apple de alguém da família.'),
        ('Crianças', 'O PBucks foi feito para ser usado em família, com os responsáveis no comando: são eles que criam a família, convidam as crianças e decidem as missões e os prêmios. A Alysoft não coleta nenhuma informação de crianças (nem de adultos). O app não tem anúncios, compras, links para fora nem contato com pessoas de fora da família.'),
        ('Fotos', 'Se você escolher uma foto para um prêmio, o app recebe só essa foto, pelo seletor do sistema, e a guarda junto com os dados da família. O app não pede acesso à sua biblioteca de fotos.'),
        ('Avisos (notificações)', 'Os avisos ("missão feita", "prêmio liberado") são entregues pelo serviço de notificações da Apple, a partir do iCloud da família. Eles não passam por servidores da Alysoft. Você pode desligá-los em Ajustes.'),
        ('Análise de uso, anúncios e rastreamento', 'O app não tem anúncios, ferramentas de análise ou de rastreamento, nem SDKs de terceiros. Ele não rastreia você em outros apps ou sites.'),
        ('Diário técnico no aparelho', 'Para ajudar a entender problemas de sincronização, o app mantém no aparelho um pequeno diário técnico (horários, contagens e códigos de erro, sem nomes nem textos digitados). Ele não é enviado a ninguém.'),
        ('Como apagar os dados', 'Quem criou a família pode apagá-la no app (Família &gt; Família e ajustes): todos os dados são removidos do iCloud, para todos os participantes. Quem foi convidado pode sair da família no mesmo lugar. Apagar o app remove os dados guardados no aparelho. Você também pode gerenciar os dados do app em Ajustes &gt; [seu nome] &gt; iCloud.'),
        ('Relatórios de falha', 'Se você optou por compartilhar dados de análise com desenvolvedores nos ajustes do aparelho, a Apple pode nos enviar relatórios de falha anônimos. Eles não contêm dados pessoais e servem apenas para corrigir erros.'),
        ('Mudanças nesta política', 'Se esta política mudar, a nova versão será publicada nesta página, com a nova data.'),
        ('Contato', 'Dúvidas sobre privacidade? Escreva para <a href="mailto:{mail}">{mail}</a>.'),
    ],
)

T['en'] = dict(
    html='en', other='pt', other_name='Português', base='../', root='en/',
    s_title='PBucks — Support',
    s_desc='PBucks: family missions and rewards for iPhone, iPad, Mac and Apple TV. How it works, help, FAQ and contact.',
    og_title='PBucks — missions that turn into rewards',
    og_desc='Guardians set missions and prizes, kids complete them, earn PBucks and trade them for what the family agreed on.',
    tag='Missions that turn into rewards.',
    tag2='For the whole family, on iPhone, iPad, Mac and Apple TV',
    how='How it works', help='Help &amp; FAQ', help_short='Help', contact='Contact',
    h_intro='Household routine, turned into a game',
    intro='In PBucks, guardians create missions (make the bed, read, do homework) and prizes (an ice cream, a day out, extra screen time). Kids mark what they did, guardians approve, and every approved mission pays PBucks to spend in the family shop. The app is in Brazilian Portuguese.',
    cards=[
        ('obj-check', 'Missions your way', 'Daily, weekly or monthly, worth what you decide, for one child or for all. The app can remind the child at the time you set.'),
        ('obj-gift', 'The family\'s own prizes', 'Guardians stock the shop: each prize has a price in PBucks and can have a photo. The child asks to redeem and you hand it over.'),
        ('obj-trophy', 'Real progress', 'Streaks, levels, weekly charts and each child\'s champion missions, to watch the habit grow.'),
        ('obj-lock', 'No account, no server', 'No sign-up and no password. Everything lives in the family\'s own iCloud and only invited people get in.'),
    ],
    alts=['Today\'s missions on the child\'s iPhone', 'The guardian approves finished missions', 'The family\'s prize shop', 'The family scoreboard on Apple TV'],
    steps=[
        ('Create the family.', 'Open PBucks on a guardian\'s device, say what the kids call you and name the family.'),
        ('Invite everyone.', 'In Família, add each child and the other guardians. Each person gets an invitation (a link or a QR code) and opens it on their own device.'),
        ('Set missions and prizes.', 'Choose what earns PBucks and how much, and what they can buy in the shop.'),
        ('The child marks, you approve.', 'The child taps "Fiz!" (Done!). You get a notification, approve it (or not) and the PBucks land in the child\'s vault.'),
        ('Prize time.', 'With enough PBucks, the child asks for a prize in the shop. You release it when you hand the prize over.'),
    ],
    blocks=[
        ('Guardian', 'Creates missions and prizes, approves, gives bonuses and follows progress.'),
        ('Child', 'Sees the day\'s missions, marks what is done, saves PBucks and picks prizes.'),
        ('Apple TV', 'Shows the family scoreboard in the living room. It only shows: nothing is approved or changed there.'),
    ],
    help_sub='What people ask most about PBucks.',
    faq=[
        ('Do I need to create an account?', '<p>No. PBucks uses the device\'s iCloud to store and sync the family. You only need to be signed in to your Apple Account in Settings, with iCloud on.</p>'),
        ('Does each person need their own device?', '<p>Yes. Each guardian and each child uses PBucks on a device with their own Apple Account (a child can use a child account from Family Sharing). That is how the app knows who is who.</p>'),
        ('How do I invite someone?', '<p>In <b>Família</b>, add the person and send the invitation: a link (by message or e-mail) or a QR code to scan with the camera. Each invitation works once. If it gets lost, make another.</p>'),
        ('The invitation opened, but the person did not join.', '<p>Check that PBucks is installed on their device and that they are signed in to their Apple Account. Then make a new invitation in <b>Família</b> and ask them to open it again.</p>'),
        ('How do I put the scoreboard on Apple TV?', '<p>Install PBucks on the Apple TV and use the Apple Account of someone in the family on it. The scoreboard appears by itself and turns pages every few seconds; the arrows on the remote turn them too.</p>'),
        ('Are PBucks real money?', '<p>No. PBucks are the family\'s points, with no cash value. Guardians decide what they buy, in the prize shop.</p>'),
        ('I am not getting notifications.', '<p>Check in Settings &gt; Notifications that PBucks is allowed. Notifications come through iCloud, so the device must be online.</p>'),
        ('I approved a mission by mistake.', '<p>Make an adjustment on the child\'s page: a bonus or a discount, with a reason. It goes into the child\'s history.</p>'),
        ('Can there be more than one guardian?', '<p>Yes. Invite the other guardians in <b>Família</b>. They all see the same missions and can approve.</p>'),
        ('How do I delete the family\'s data?', '<p>Whoever created the family can delete it in <b>Família &gt; Família e ajustes</b>: this removes everything from iCloud, for everyone. An invited person can leave the family in the same place.</p>'),
        ('How much does it cost?', '<p>PBucks is free, with no ads and no in-app purchases.</p>'),
        ('Something is not working.', '<p>Close PBucks and open it again, with an internet connection. If the problem persists, write to us with your device model and system version. We read every message.</p>'),
    ],
    talk_h='Talk to us', talk_p='Questions, ideas or a bug that slipped through? We would love to hear from you.', subject='PBucks support',
    foot='PBucks for iPhone, iPad, Mac and Apple TV', privacy='Privacy Policy', support='Support',
    p_title='PBucks — Privacy Policy',
    p_desc='Privacy Policy for PBucks (iPhone, iPad, Mac and Apple TV). Alysoft collects no personal data.',
    pill='✓ No data collected by Alysoft', p_h1='Privacy Policy', p_date='Effective date: December 10, 2026',
    p_intro='PBucks ("the app") is a missions-and-rewards app for families, made by Alysoft for iPhone, iPad, Mac and Apple TV. The short version: <b>Alysoft does not collect, receive, sell or share any personal data.</b> The app has no server of its own: what the family records stays in the family\'s own iCloud.',
    p_secs=[
        ('What the family records in the app', 'To work, the app stores what guardians and children type: the family\'s name, each person\'s name or nickname, the chosen avatar, the children\'s year of birth, the missions and prizes (including a photo, if you choose one), what each child did, the PBucks earned and spent, the messages exchanged on prize requests and, if you send an invitation by e-mail from the app, the address you typed.'),
        ('Where it is kept', 'This data is kept <b>on the device and in the iCloud of the person who created the family</b>, in a private area of iCloud (CloudKit, an Apple service), and is synced only with the people the family invited. <b>Alysoft has no access to that area</b> and cannot see, copy or recover this data. Apple\'s handling of it is described in <a href="{apple}" rel="noopener">Apple\'s Privacy Policy</a> and in the <a href="{icloud}" rel="noopener">iCloud data security overview</a>.'),
        ('Who sees the family\'s data', 'Only the members of the family: the guardians and children who accepted an invitation. Each invitation works only once. An Apple TV shows the scoreboard only when it uses the Apple Account of someone in the family.'),
        ('Children', 'PBucks is made to be used as a family, with guardians in charge: they create the family, invite the children and decide the missions and prizes. Alysoft does not collect any information from children (or from adults). The app has no ads, no purchases, no outside links and no contact with people outside the family.'),
        ('Photos', 'If you choose a photo for a prize, the app receives only that photo, through the system picker, and stores it with the family\'s data. The app does not ask for access to your photo library.'),
        ('Notifications', 'Notifications ("mission done", "prize released") are delivered by Apple\'s notification service, from the family\'s iCloud. They do not pass through any Alysoft server. You can turn them off in Settings.'),
        ('Analytics, advertising and tracking', 'The app contains no advertising, no analytics or tracking tools and no third-party SDKs. It does not track you across apps or websites.'),
        ('Technical log on the device', 'To help understand sync problems, the app keeps a small technical log on the device (times, counts and error codes, with no names and no typed text). It is not sent to anyone.'),
        ('How to delete the data', 'Whoever created the family can delete it in the app (Família &gt; Família e ajustes): all data is removed from iCloud, for every member. An invited person can leave the family in the same place. Deleting the app removes the data kept on the device. You can also manage the app\'s data in Settings &gt; [your name] &gt; iCloud.'),
        ('Crash reports', 'If you have chosen to share analytics with app developers in your device settings, Apple may provide us with anonymous crash reports. They contain no personal information and are used only to fix bugs.'),
        ('Changes to this policy', 'If this policy ever changes, the new version will be posted on this page with a new effective date.'),
        ('Contact', 'Questions about privacy? Write to <a href="mailto:{mail}">{mail}</a>.'),
    ],
)

SHOTS = ['shot-missions.jpg', 'shot-approve.jpg', 'shot-shop.jpg', 'shot-tv.jpg']


def fill(s):
    return s.replace('{apple}', APPLE).replace('{icloud}', ICLOUD).replace('{mail}', MAIL)


def head(t, page, title, desc, extra=''):
    path = '' if page == 'index' else 'privacy.html'
    return f'''<!doctype html>
<html lang="{t['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{extra}<link rel="alternate" hreflang="pt-BR" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}en/{path}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
<meta name="theme-color" content="#06262c">
<link rel="icon" href="{t['base']}img/favicon.png">
<link rel="apple-touch-icon" href="{t['base']}img/apple-touch-icon.png">
<link rel="stylesheet" href="{t['base']}style.css">
</head>
<body>
'''


def other_link(t, page):
    path = '' if page == 'index' else 'privacy.html'
    href = ('en/' if t['other'] == 'en' else '../') + path
    return f'<a class="lang" href="{href or "./"}" hreflang="{T[t["other"]]["html"]}" lang="{T[t["other"]]["html"]}">{t["other_name"]}</a>'


def footer(t, page, link):
    return f'''<footer>
  © 2026 Alysoft · {t['foot']} · {link} · {other_link(t, page)}
</footer>
</body>
</html>
'''


def index_page(lang):
    t = T[lang]
    b = t['base']
    og = (f'<meta property="og:title" content="{t["og_title"]}">\n'
          f'<meta property="og:description" content="{t["og_desc"]}">\n'
          f'<meta property="og:image" content="{SITE}img/shot-tv.jpg">\n')
    cards = '\n'.join(f'    <div class="card"><img src="{b}img/{art}.png" alt=""><h3>{h}</h3><p>{p}</p></div>' for art, h, p in t['cards'])
    shots = '\n'.join(f'    <img class="{"wide" if SHOTS[i] == "shot-tv.jpg" else "tall"}" src="{b}img/{SHOTS[i]}" alt="{a}" loading="lazy">'
                      for i, a in enumerate(t['alts']))
    steps = '\n'.join(f'    <li><b>{h}</b><br>{s}</li>' for h, s in t['steps'])
    blocks = '\n'.join(f'    <div><b>{h}</b>{s}</div>' for h, s in t['blocks'])
    faq = '\n\n'.join(f'  <details{" open" if i == 0 else ""}><summary>{q}</summary>\n    {a}</details>' for i, (q, a) in enumerate(t['faq']))
    subject = t['subject'].replace(' ', '%20')
    body = f'''<header class="hero">
  <div class="langbar">{other_link(t, 'index')}</div>
  <div class="hero-inner">
    <img class="logo" src="{b}img/logo.png" alt="PBucks">
    <p class="tag">{t['tag']}</p>
    <p class="tag2">{t['tag2']}</p>
    <div class="btns">
      <a class="btn" href="#how">{t['how']}</a>
      <a class="btn alt" href="#help">{t['help']}</a>
      <a class="btn alt" href="#contact">{t['contact']}</a>
    </div>
  </div>
</header>

<main>
<section class="wrap">
  <div class="intro">
    <img class="buck" src="{b}img/buck.png" alt="">
    <div>
      <h2>{t['h_intro']}</h2>
      <p class="sub">{t['intro']}</p>
    </div>
  </div>
  <div class="grid">
{cards}
  </div>
</section>

<section class="wrap">
  <div class="shots">
{shots}
  </div>
</section>

<section class="wrap" id="how">
  <h2>{t['how']}</h2>
  <ol class="steps">
{steps}
  </ol>
  <div class="blocks">
{blocks}
  </div>
</section>

<section class="wrap" id="help">
  <h2>{t['help']}</h2>
  <p class="sub">{t['help_sub']}</p>

{faq}
</section>

<section class="wrap" id="contact">
  <div class="contact">
    <h2>{t['talk_h']}</h2>
    <p>{t['talk_p']}</p>
    <a class="mail" href="mailto:{MAIL}?subject={subject}">{MAIL}</a>
  </div>
</section>
</main>

'''
    return fill(head(t, 'index', t['s_title'], t['s_desc'], og) + body + footer(t, 'index', f'<a href="privacy.html">{t["privacy"]}</a>'))


def privacy_page(lang):
    t = T[lang]
    secs = '\n\n'.join(f'  <h2>{h}</h2>\n  <p>{p}</p>' for h, p in t['p_secs'])
    body = f'''<div class="top">
  <a href="./"><img src="{t['base']}img/logo.png" alt="PBucks"></a>
  <nav><a href="./#how">{t['how']}</a><a href="./#help">{t['help_short']}</a><a href="./#contact">{t['contact']}</a>{other_link(t, 'privacy')}</nav>
</div>
<article class="doc">
  <span class="pill">{t['pill']}</span>
  <h1>{t['p_h1']}</h1>
  <p class="sub">{t['p_date']}</p>

  <p>{t['p_intro']}</p>

{secs}
</article>
'''
    return fill(head(t, 'privacy', t['p_title'], t['p_desc']) + body + footer(t, 'privacy', f'<a href="./">{t["support"]}</a>'))


here = os.path.dirname(os.path.abspath(__file__))
for lang in T:
    folder = os.path.join(here, T[lang]['root'])
    os.makedirs(folder, exist_ok=True)
    for name, html in (('index.html', index_page(lang)), ('privacy.html', privacy_page(lang))):
        with open(os.path.join(folder, name), 'w', encoding='utf-8') as f:
            f.write(html)
print('built', ', '.join(T))

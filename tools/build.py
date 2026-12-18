"""Generate the static pages of seohyunleee.com (index.html + pages/*.html) from one data block.

Edit PUBS / AWARDS / EXPERIENCE below, then run:  python3 tools/build.py
"""
import html
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
CSS_V, JS_V = 16, 2

ICON = {
    'arXiv': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>',
    'Paper': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5a2 2 0 0 1 2-2h9l5 5v11a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><path d="M8 12h8M8 16h8M8 8h4"/></svg>',
    'Code': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.26c0 4.52 2.87 8.35 6.84 9.7.5.1.68-.22.68-.49 0-.24-.01-.87-.01-1.71-2.78.62-3.36-1.2-3.36-1.2-.46-1.2-1.13-1.52-1.13-1.52-.92-.65.07-.64.07-.64 1.02.07 1.56 1.06 1.56 1.06.9 1.58 2.36 1.12 2.94.86.09-.67.35-1.12.63-1.37-2.22-.26-4.56-1.14-4.56-5.06 0-1.12.39-2.04 1.03-2.76-.1-.26-.45-1.33.1-2.76 0 0 .84-.28 2.75 1.05A9.2 9.2 0 0 1 12 7.07c.85 0 1.7.12 2.5.34 1.9-1.33 2.74-1.05 2.74-1.05.56 1.43.21 2.51.11 2.76.64.72 1.02 1.64 1.02 2.76 0 3.93-2.34 4.8-4.57 5.05.36.32.68.95.68 1.92 0 1.38-.01 2.49-.01 2.83 0 .27.18.6.69.49A10.04 10.04 0 0 0 22 12.26C22 6.58 17.52 2 12 2Z"/></svg>',
    'Project': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
    'Video': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.52.85l10.5-6.5a1 1 0 0 0 0-1.7L9.52 4.65A1 1 0 0 0 8 5.5z"/></svg>',
    'zoom': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    'trophy': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8.5 20h7M10 17h4"/></svg>',
    'cv': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg>',
}

ME = 'Seohyun Lee'
PUBS = [
    dict(id='cepo', name='CEPO', rest='A General Framework for Improving Prompt Optimization in Multi-Agent Systems',
         venue='ICLR 2027', group='pub', first=True, collab='Google Cloud AI', img='cepo.webp',
         authors='Jongha Kim*, Seohyun Lee*, Jonathan Minho Chung, Jinsung Yoon, Hyunwoo J. Kim',
         links=[('arXiv', 'arXiv', 'https://arxiv.org/abs/2610.34722'), ('Project', 'Project', 'https://mlv.kaist.ac.kr/CEPO/')]),
    dict(id='videogps', name='VideoGPS', rest='Navigating an Agent-Readable Video Map for Long-Video QA',
         venue='AAAI 2027', group='pub', first=True, collab='Hanwha Vision', img='videogps.webp',
         authors='Seohyun Lee*, Joonmyung Choi*, Seoung Choi, Jonathan Minho Chung, Chahyeon Kim, Sanghyeok Lee, Heera Kim, Nuri Kim, Hyunwoo J. Kim',
         links=[('Project', 'Project', 'https://mlv.kaist.ac.kr/VideoGPS/'), ('Code', 'Code (coming soon)', 'https://github.com/mlvlab/VideoGPS')]),
    dict(id='videoecho', name='Reason in the Words You Speak', rest='Idiolectal Paraphrasing Off-Policy Traces for Reasoning Distillation in VideoLLMs',
         venue='NeurIPS 2026', group='pub', first=False, collab='Google Cloud AI', img='videoecho.webp',
         authors='Ji Soo Lee, Jinyoung Park, Seohyun Lee, Jongha Kim, Joonmyung Choi, Jinsung Yoon, Hyunwoo J. Kim',
         links=[('arXiv', 'arXiv', 'https://arxiv.org/abs/2608.26684'), ('Code', 'Code', 'https://github.com/mlvlab/VideoEcho-R1')]),
    dict(id='videosearchr1', name='VideoSearch-R1', rest='Iterative Video Retrieval and Reasoning via Soft Query Refinement',
         venue='ECCV 2026', group='pub', first=True, img='videosearchr1.png?v=2', tags=['Oral &middot; Video4Real @ ECCV 2026'],
         authors='Seohyun Lee*, Seoung Choi*, Dohwan Ko*, Jongha Kim, Hyunwoo J. Kim',
         links=[('arXiv', 'arXiv', 'https://arxiv.org/abs/2607.00446'), ('Code', 'Code', 'https://github.com/mlvlab/VideoSearch-R1'), ('Project', 'Project', 'https://mlvlab.github.io/VideoSearch-R1/')]),
    dict(id='moegrpo', name='MoE-GRPO', rest='Optimizing Mixture-of-Experts via Reinforcement Learning in Vision-Language Models',
         venue='CVPR 2026', group='pub', first=False, img='moe-grpo.png',
         authors='Dohwan Ko, Jinyoung Park, Seoung Choi, Sanghyeok Lee, Seohyun Lee, Hyunwoo J. Kim',
         links=[('arXiv', 'arXiv', 'https://arxiv.org/abs/2603.24984'), ('Code', 'Code', 'https://github.com/mlvlab/MoE-GRPO'),
                ('Paper', 'Paper', 'https://openaccess.thecvf.com/content/CVPR2026/html/Ko_MoE-GRPO_Optimizing_Mixture-of-Experts_via_Reinforcement_Learning_in_Vision-Language_Models_CVPR_2026_paper.html')]),
    dict(id='drsimon', name='DR.SIMON', rest='Domain-wise Rewrite for Segment-Informed Medical Oversight Network',
         venue='MedAGI Workshop @ MICCAI 2025', group='pub', first=True, img='drsimon.png', tags=['Oral', 'Best Paper Award'],
         authors='Seohyun Lee, Suhyun Choe, Jaeha Choi, Jin Won Lee',
         links=[('Paper', 'Paper', 'https://doi.org/10.1007/978-3-032-07845-2_10'), ('Code', 'Code', 'https://github.com/drsimon-rewrite/DR.SIMON'), ('Project', 'Project', 'https://drsimon-rewrite.github.io/')]),
    dict(id='odpg', name='ODPG', rest='Outfitting Diffusion with Pose-Guided Conditions',
         venue='VISAPP 2025', group='pub', first=True, img=['odpg1.png', 'odpg2.png', 'odpg3.png'], tags=['Oral', 'Conference Registration Grant'],
         authors='Seohyun Lee*, Jintae Park*, Sanghyeok Park*',
         links=[('arXiv', 'arXiv', 'https://arxiv.org/abs/2501.06769'), ('Code', 'Code', 'https://github.com/seohyun8825/ODPG-Outfitting-Diffusion-with-Pose-Guided-conditions-'),
                ('Paper', 'Paper', 'https://www.scitepress.org/publishedPapers/2025/131506/pdf/index.html')]),
    dict(id='videofoundry', name='VideoFoundry', rest='A Self-Evolving Agentic Data Engine for Scalable Video Collection and Annotation',
         venue='Under Review', group='review', first=True, collab='Hanwha Vision', img='videofoundry.webp',
         authors='Seohyun Lee*, Dohwan Ko*, Jihwan Park, Jinyoung Park, Sihyeon Kim, Joonmyung Choi, Jaewon Chu, Heera Kim, Nuri Kim, Hyunwoo J. Kim',
         links=[('arXiv', 'arXiv', 'https://arxiv.org/abs/2612.26190'), ('Project', 'Project', 'https://mlv.kaist.ac.kr/VideoFoundry/')]),
    dict(id='mmenterprise', name='MMEnterprise-Bench', rest='Evaluating Enterprise Agents over Evolving Multimodal Records',
         venue='Under Review', group='review', first=True, img='mmenterprise.webp',
         authors='Seohyun Lee*, Jongha Kim*, Dohwan Ko, Ji Soo Lee, Seoung Choi, Jayun Koo, Hyunwoo J. Kim',
         links=[('arXiv', 'arXiv', 'https://arxiv.org/abs/2610.27911'), ('Code', 'Code', 'https://github.com/mlvlab/MMEnterprise-Bench')]),
    dict(id='exaone', name='EXAONE 4.0 VL', rest='Vision-Language Foundation Model for Enterprise AI Agent',
         venue='LG AI Talk Concert 2025', group='talk', first=False, img='exaone.png', dark=True,
         authors_html='Main contributor, LG AI Research',
         links=[('Video', 'Video', 'https://www.youtube.com/watch?v=EGzIMo4AizA&t=1323s')]),
]
GROUPS = [('pub', 'Publications'), ('review', 'Under Review'), ('talk', 'Technical Contribution')]


NEWS = [
    ('Dec 2026', 'paper', '<a href="https://arxiv.org/abs/2610.34722" target="_blank" rel="noopener">CEPO</a> was accepted to <b>ICLR 2027</b>.'),
    ('Dec 2026', 'preprint', 'The <a href="https://arxiv.org/abs/2612.26190" target="_blank" rel="noopener">VideoFoundry</a> preprint is out on arXiv.'),
    ('Nov 2026', 'paper', '<a href="https://mlv.kaist.ac.kr/VideoGPS/" target="_blank" rel="noopener">VideoGPS</a> was accepted to <b>AAAI 2027</b>.'),
    ('Nov 2026', 'career', 'Started a research internship at <b>NAVER Cloud</b>.'),
    ('Oct 2026', 'preprint', 'Preprints of <a href="https://arxiv.org/abs/2610.27911" target="_blank" rel="noopener">MMEnterprise-Bench</a> and <a href="https://arxiv.org/abs/2610.34722" target="_blank" rel="noopener">CEPO</a> are out on arXiv.'),
    ('Sep 2026', 'paper', '<a href="https://arxiv.org/abs/2608.26684" target="_blank" rel="noopener">Reason in the Words You Speak</a> was accepted to <b>NeurIPS 2026</b>.'),
    ('Jul 2026', 'paper', '<a href="https://mlvlab.github.io/VideoSearch-R1/" target="_blank" rel="noopener">VideoSearch-R1</a> was accepted to <b>ECCV 2026</b>.'),
    ('Mar 2026', 'career', 'Started my integrated M.S./Ph.D. at <b>KAIST</b>, in the MLV Lab.'),
    ('Feb 2026', 'paper', '<a href="https://arxiv.org/abs/2603.24984" target="_blank" rel="noopener">MoE-GRPO</a> was accepted to <b>CVPR 2026</b>.'),
    ('Oct 2025', 'award', '<a href="https://drsimon-rewrite.github.io/" target="_blank" rel="noopener">DR.SIMON</a> received the <b>Best Paper Award</b> at the MedAGI Workshop @ MICCAI 2025.'),
]
NEWS_TAG = {'paper': 'Accepted', 'preprint': 'Preprint', 'career': 'Career', 'award': 'Award'}


def authors_html(p):
    if 'authors_html' in p:
        return p['authors_html']
    out = []
    for a in p['authors'].split(', '):
        star = a.endswith('*')
        n = html.escape(a.rstrip('*'))
        if n == ME:
            n = f'<span class="me">{n}</span>'
        out.append(n + ('<sup>*</sup>' if star else ''))
    return ', '.join(out)


VENUE_CLS = {'AAAI': 'aaai', 'NeurIPS': 'neurips', 'ECCV': 'eccv', 'CVPR': 'cvpr'}
COLLAB = {
    'Google Cloud AI': '<span class="collab-name" role="img" aria-label="Google"><span class="g-blue">G</span><span class="g-red">o</span><span class="g-gold">o</span><span class="g-blue">g</span><span class="g-green">l</span><span class="g-red">e</span></span><span class="collab-name collab-charcoal"> Cloud AI</span>',
    'Hanwha Vision': '<span class="collab-name collab-hanwha">Hanwha Vision</span>',
}


def badge(venue, group='pub'):
    cls = {'review': ' review', 'talk': ' talk'}.get(group, '')
    return f'<span class="badge{cls}">{"Under Review" if group == "review" else venue}</span>'


def pub_card(p, root):
    imgs = p['img'] if isinstance(p['img'], list) else [p['img']]
    base = f'{root}src/images/publications/'
    alt = f"{p['name']} overview figure"
    if len(imgs) > 1:
        inner = ''.join(f'<img class="slide{" active" if i == 0 else ""}" src="{base}{s}" alt="{alt} {i + 1}" loading="lazy" />' for i, s in enumerate(imgs))
        slides = ' data-slides'
    else:
        inner = f'<img src="{base}{imgs[0]}" alt="{alt}" loading="lazy" />'
        slides = ''
    cls = 'pub-fig' + (' dark' if p.get('dark') else '')
    tags = badge(p['venue'], p['group']) + ''.join(f'<span class="badge award">{t}</span>' for t in p.get('tags', []))
    data_tags = ' '.join(filter(None, ['all', p['group'], 'first' if p['first'] else '']))
    collab = f'\n              <p class="collab">In collaboration with {COLLAB[p["collab"]]}</p>' if p.get('collab') else ''
    links = ''.join(f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{ICON[k]}{t}</a>' for k, t, u in p['links'])
    links = f'\n              <div class="links">{links}</div>' if links else ''
    return f"""          <li class="pub reveal" id="{p['id']}" data-tags="{data_tags}">
            <div class="pub-visual">
              <button class="{cls}" type="button" data-zoom{slides} data-caption="{html.escape(p['name'])}: {html.escape(p['rest'])}" aria-label="Enlarge figure: {html.escape(p['name'])}">{inner}</button>
            </div>
            <div class="pub-body">
              <div class="pub-tags">{tags}</div>
              <h3>{html.escape(p['name'])}: {html.escape(p['rest'])}</h3>
              <p class="authors">{authors_html(p)}</p>{collab}{links}
            </div>
          </li>"""


SOCIALS = '''<a class="icon-btn" href="mailto:seohyunlee@kaist.ac.kr" aria-label="Email" title="Email"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg></a>
              <a class="icon-btn" href="https://scholar.google.com/citations?hl=ko&user=WXTvNO8AAAAJ" target="_blank" rel="noopener" aria-label="Google Scholar" title="Google Scholar"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 1 10l11 7 9-5.73V17h2v-7zM5.5 14.6V18c0 1.9 2.9 3.5 6.5 3.5s6.5-1.6 6.5-3.5v-3.4L12 18.7z"/></svg></a>
              <a class="icon-btn" href="https://github.com/seohyun8825" target="_blank" rel="noopener" aria-label="GitHub" title="GitHub">''' + ICON['Code'] + '''</a>
              <a class="icon-btn" href="https://www.linkedin.com/in/seohyun-lee-783606327" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5C4.98 4.88 3.86 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.5 8h4V23h-4V8zM8 8h3.8v2.05h.05c.53-1 1.82-2.05 3.75-2.05 4.01 0 4.75 2.64 4.75 6.06V23h-4v-6.64c0-1.58-.03-3.62-2.21-3.62-2.21 0-2.55 1.73-2.55 3.51V23H8V8z"/></svg></a>
              <a class="icon-btn" href="https://huggingface.co/happy8825" target="_blank" rel="noopener" aria-label="Hugging Face" title="Hugging Face"><img src="{root}src/images/hf-logo.png" alt="" width="18" height="18" /></a>'''

AUDIO = '''    <audio id="bg-audio" src="{root}src/media/luxury.mp3" preload="none" loop></audio>
    <div class="audio-controls">
      <button id="audio-toggle" class="audio-toggle off" type="button" aria-pressed="false" aria-label="Toggle background music" title="Toggle background music">
        <svg class="icon icon-on" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 9v6h4l5 4V5L7 9H3zm12.5 3c0-1.77-1.02-3.29-2.5-4.03v8.06c1.48-.74 2.5-2.26 2.5-4.03zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/></svg>
        <svg class="icon icon-off" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3 3 4.27 7.73 9H3v6h4l5 4v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4 9.91 6.09 12 8.18V4z"/></svg>
      </button>
    </div>'''


def page(title, desc, active, root, body):
    nav = [('about', 'About', '/'), ('publications', 'Publications', '/pages/publications.html'), ('awards', 'Awards', '/pages/awards.html')]
    links = ''.join(f'<a href="{u}" class="nav-link{" active" if k == active else ""}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>' for k, t, u in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="https://www.seohyunleee.com/" />
    <meta property="og:image" content="https://www.seohyunleee.com/src/images/avatar.jpg" />
    <meta name="theme-color" content="#ffffff" />
    <link rel="icon" type="image/png" href="{root}src/images/favicon.png?v=2" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="{root}styles.css?v={CSS_V}" />
  </head>
  <body>
    <header class="site-header">
      <nav class="nav" aria-label="Primary">
        <a class="brand" href="/"><img src="{root}src/images/favicon.png?v=2" alt="" width="30" height="30" /><span>Seohyun Lee</span></a>
        <div class="nav-links">{links}<a href="/cv.pdf" class="nav-link cv" target="_blank" rel="noopener">CV</a></div>
      </nav>
    </header>

    <main id="app">
{body}
    </main>

    <footer class="footer">
      <div class="wrap">
        <p>&copy; <span id="year">2026</span> Seohyun Lee</p>
        <p><a href="mailto:seohyunlee@kaist.ac.kr">seohyunlee@kaist.ac.kr</a></p>
      </div>
    </footer>

{AUDIO.format(root=root)}

    <script src="{root}scripts/site.js?v={JS_V}"></script>
  </body>
</html>
'''


EXPERIENCE = [
    dict(logo='naver-cloud.png', kind='wordmark', name='NAVER Cloud', now=True, when='Nov 2026 &ndash; Present', role='Research Intern',
         desc='Advised by <a class="prose-link" href="https://taeoh-kim.github.io/" target="_blank" rel="noopener">Taeoh Kim</a>.'),
    dict(logo='lg-ai-research.png', kind='wordmark', name='LG AI Research', when='Mar 2025 &ndash; Aug 2025', role='Intern, EXAONE-VL Post-Training Team',
         desc='Worked on agentic data generation and supervised fine-tuning for EXAONE-VL.'),
    dict(logo='lg-ai-research.png', kind='wordmark', name='LG AI Research', when='Jan 2025 &ndash; Mar 2025', role='Intern, Vision Lab, Deep Document Understanding Squad',
         desc='Led development of an OCR model deployed in ChatEXAONE.'),
]
EDUCATION = [
    dict(logo='kaist.png', kind='seal', name='KAIST', place='Daejeon, South Korea', when='Mar 2026 &ndash; Present', role='Integrated M.S./Ph.D., School of Computing',
         desc='<a class="prose-link" href="https://mlv.kaist.ac.kr/" target="_blank" rel="noopener">MLV Lab</a>, advised by Prof. Hyunwoo J. Kim.'),
    dict(logo='korea-univ.png', kind='seal', name='Korea University', place='Seoul, South Korea', when='Feb 2026', role='B.S., International Studies &amp; Computer Science',
         desc='Double major.'),
]


def tl_rows(items):
    out = []
    for it in items:
        w = 138 if it['kind'] == 'wordmark' else 44
        now = '<span class="now">Now</span>' if it.get('now') else ''
        place = f'<span class="tl-place">{it["place"]}</span>' if it.get('place') else ''
        out.append(f'''<li class="tl-item">
                <img class="logo-img {it['kind']}" src="/src/images/{it['logo']}" alt="" width="{w}" height="44" />
                <div class="tl-body">
                  <div class="tl-top"><div class="tl-name"><b>{it['name']}</b>{now}{place}</div><time>{it['when']}</time></div>
                  <p class="tl-role">{it['role']}</p>
                  <p class="tl-desc">{it['desc']}</p>
                </div>
              </li>''')
    return '\n              '.join(out)


def tl_cols():
    return f'''          <div class="tl-stack">
            <div class="tl-group reveal">
              <h3>Education</h3>
              <ul class="tl card">
              {tl_rows(EDUCATION)}
              </ul>
            </div>
            <div class="tl-group reveal">
              <h3>Research Experience</h3>
              <ul class="tl card logos-wide">
              {tl_rows(EXPERIENCE)}
              </ul>
            </div>
          </div>'''


def home():
    root = './'
    selected = '\n'.join(pub_card(p, root) for p in PUBS if p['first'])
    news = '\n'.join(f'              <li><time>{d}</time><span class="ntag {k}">{NEWS_TAG[k]}</span><p>{t}</p></li>' for d, k, t in NEWS)
    venues = ''.join(f'<li>{badge(v)}</li>' for v in ['ICLR 2027', 'AAAI 2027', 'NeurIPS 2026', 'ECCV 2026', 'ECCV Workshop 2026', 'CVPR 2026', 'MICCAI Workshop 2025', 'VISAPP 2025'])
    body = f'''      <section class="hero">
        <div class="wrap">
          <div class="hero-grid">
            <div class="hero-copy">
              <h1 class="reveal">Seohyun Lee</h1>
              <p class="role reveal"><span>Integrated M.S./Ph.D. Student at <a href="https://mlv.kaist.ac.kr/" target="_blank" rel="noopener">KAIST MLV Lab</a></span><span class="sep" aria-hidden="true">&middot;</span><span>Research Intern at <a href="https://www.navercloudcorp.com/" target="_blank" rel="noopener">NAVER Cloud</a></span></p>
              <div class="about reveal">
                <p>I am an integrated M.S./Ph.D. student in the School of Computing at <strong class="org kaist">KAIST</strong>, advised by Prof.&nbsp;Hyunwoo&nbsp;J.&nbsp;Kim at the <a href="https://mlv.kaist.ac.kr/" target="_blank" rel="noopener">MLV&nbsp;Lab</a>. I am currently a research intern at <strong class="org naver">NAVER&nbsp;Cloud</strong>, where I am advised by <a href="https://taeoh-kim.github.io/" target="_blank" rel="noopener">Taeoh&nbsp;Kim</a>.</p>
                <p>Previously, I interned at <a class="org lg" href="https://www.lgresearch.ai/" target="_blank" rel="noopener">LG&nbsp;AI&nbsp;Research</a> in the Vision Lab&rsquo;s Deep Document Understanding Squad and the EXAONE-VL Post-Training Team. I received my B.S. from <strong class="org ku">Korea&nbsp;University</strong> with a double major in International Studies and Computer Science, where I explored AGI and generative models through KUBIG, the Data Science &amp; AI society, under the guidance of Prof.&nbsp;Sungbin&nbsp;Lim.</p>
                <p>My research interests lie in <span class="mk green">reliable vision-language models</span> for <span class="mk blue">video understanding</span>, <span class="mk violet">multimodal reasoning</span>, and <span class="mk amber">agentic interaction</span>. I am especially interested in <span class="mk green">post-training</span>, <span class="mk violet">inference-time reasoning</span>, and <span class="mk blue">multimodal retrieval</span> for enabling models to reason, verify, and adapt across multimodal environments.</p>
              </div>
              <div class="cta-row reveal">
                <a class="button primary" href="/pages/publications.html">Publications {ICON['arrow']}</a>
                <a class="button" href="/cv.pdf" target="_blank" rel="noopener">{ICON['cv']} CV</a>
                <div class="socials">
              {SOCIALS.format(root=root)}
                </div>
              </div>
            </div>
            <aside class="hero-side">
              <div class="portrait reveal">
                <img src="./src/images/avatar.jpg" alt="Portrait of Seohyun Lee" width="460" height="460" />
              </div>
              <div class="interests card reveal">
                <h3>Research Interests</h3>
                <div class="interest blue"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M7 5v14M17 5v14M3 10h4M3 14h4M17 10h4M17 14h4"/></svg></span><div><b>Video understanding</b><span>Long-video QA, retrieval, and temporal reasoning.</span></div></div>
                <div class="interest amber"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V4M9 13h.01M15 13h.01M2 13v2M22 13v2"/></svg></span><div><b>Agentic VLMs</b><span>Multi-agent workflows and prompt optimization.</span></div></div>
                <div class="interest green"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v6c0 4.5 3.2 7.8 8 9 4.8-1.2 8-4.5 8-9V6z"/><path d="m9 12 2.2 2.2L15.5 10"/></svg></span><div><b>Reliable VLMs</b><span>Post-training and inference-time reasoning.</span></div></div>
              </div>
            </aside>
          </div>
          <div class="venues reveal">
            <span class="label">Published at</span>
            <ul>{venues}</ul>
          </div>
        </div>
      </section>

      <section class="section band" id="news">
        <div class="wrap">
          <div class="section-head reveal"><h2>News</h2></div>
          <div class="news card reveal">
            <ul class="news-list" tabindex="0" aria-label="News, newest first">
{news}
            </ul>
          </div>
        </div>
      </section>

      <section class="section" id="experience">
        <div class="wrap">
          <div class="section-head reveal"><h2>Experience &amp; Education</h2></div>
{tl_cols()}
        </div>
      </section>

      <section class="section band" id="selected">
        <div class="wrap">
          <div class="section-head reveal">
            <div><h2>Selected Publications</h2><p class="section-sub"><sup>*</sup> Equal contribution</p></div>
            <a class="more-link" href="/pages/publications.html">All {len(PUBS)} works &rarr;</a>
          </div>
          <ul class="pub-list">
{selected}
          </ul>
        </div>
      </section>'''
    return page('Seohyun Lee', 'Seohyun Lee — integrated M.S./Ph.D. student at KAIST MLV Lab and research intern at NAVER Cloud, working on reliable vision-language models, agentic reasoning, and video understanding.', 'about', root, body)


def publications():
    root = '../'
    n = {k: sum(1 for p in PUBS if cond(p)) for k, cond in [('all', lambda p: True), ('first', lambda p: p['first']), ('pub', lambda p: p['group'] == 'pub'), ('review', lambda p: p['group'] == 'review')]}
    groups = ''
    for key, title in GROUPS:
        items = [p for p in PUBS if p['group'] == key]
        cards = '\n'.join(pub_card(p, root) for p in items)
        groups += f'''
          <div class="group">
            <div class="group-title">{title}<span>{len(items)}</span></div>
            <ul class="pub-list">
{cards}
            </ul>
          </div>'''
    body = f'''      <section class="page-hero">
        <div class="wrap">
          <h1 class="reveal">Publications</h1>
          <p class="reveal">Vision-language models, agentic reasoning, and long-video understanding. Click any figure to enlarge it.</p>
          <div class="toolbar reveal">
            <div class="filters" role="group" aria-label="Filter publications">
              <button class="chip" type="button" data-filter="all" aria-pressed="true">All<sup>{n['all']}</sup></button>
              <button class="chip" type="button" data-filter="first" aria-pressed="false">Selected<sup>{n['first']}</sup></button>
              <button class="chip" type="button" data-filter="pub" aria-pressed="false">Published<sup>{n['pub']}</sup></button>
              <button class="chip" type="button" data-filter="review" aria-pressed="false">Under review<sup>{n['review']}</sup></button>
            </div>
            <span class="legend"><sup>*</sup> Equal contribution</span>
          </div>
        </div>
      </section>

      <section>
        <div class="wrap">{groups}
        </div>
      </section>'''
    return page('Publications | Seohyun Lee', 'Publications and preprints by Seohyun Lee: CEPO (ICLR 2027), VideoGPS (AAAI 2027), VideoSearch-R1 (ECCV 2026), MoE-GRPO (CVPR 2026), and more.', 'publications', root, body)


AWARDS = [
    dict(rank='Best Paper Award', title='MedAGI Workshop @ MICCAI 2025', when='Oct 2025', img='medagi-best-paper.png', contain=True,
         desc='Awarded for <em>DR.SIMON: Domain-wise Rewrite for Segment-Informed Medical Oversight Network</em> (oral presentation).',
         links=[('Project', 'Project', 'https://drsimon-rewrite.github.io/')]),
    dict(rank='1st Place', title='LLM Innovators Challenge 2024', when='Nov 2024', img='innovators.jpg',
         desc='Korea University &times; Upstage. First place out of 56 teams, with a KRW 10M prize.',
         links=[('Code', 'Code', 'https://github.com/llm-Innovation-Challenge/ChnoAI-api')]),
    dict(rank='1st Place', title='Ambient AI Competition', when='2024', img='ambientai.png', contain=True,
         desc='Seoul National University. Developed an assistive model on a Google Coral board for visually impaired hikers.',
         links=[('Code', 'Code', 'https://github.com/seohyun8825/NIKESolo-Ambient-AI-')]),
    dict(rank='1st Place', title='KU AI Forum Poster Presentation', when='2024', img='kuaiposter.jpg',
         desc='Korea University AI Forum poster session.', links=[]),
]


def awards():
    root = '../'
    cards = ''
    for i, a in enumerate(AWARDS):
        links = ''.join(f'<a href="{u}" target="_blank" rel="noopener">{ICON[k]}{t}</a>' for k, t, u in a['links'])
        links = f'\n              <div class="links">{links}</div>' if links else ''
        cards += f'''
            <li class="award card reveal">
              <button class="award-fig{' contain' if a.get('contain') else ''}" type="button" data-zoom data-caption="{a['rank']} &middot; {a['title']}" aria-label="Enlarge image: {a['title']}">
                <img src="{root}src/images/awards/{a['img']}" alt="{a['rank']}, {a['title']}" loading="lazy" />
              </button>
              <div class="award-body">
                <span class="award-rank">{ICON['trophy']}{a['rank']}</span>
                <h3>{a['title']}</h3>
                <p>{a['desc']}</p>
                <time>{a['when']}</time>{links}
              </div>
            </li>'''
    body = f'''      <section class="page-hero">
        <div class="wrap">
          <h1 class="reveal">Awards</h1>
          <p class="reveal">Paper awards and competition wins.</p>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <ul class="award-grid">{cards}
          </ul>
        </div>
      </section>'''
    return page('Awards | Seohyun Lee', 'Awards and honors of Seohyun Lee, including the Best Paper Award at the MedAGI Workshop @ MICCAI 2025.', 'awards', root, body)


def experience():
    root = '../'
    body = f'''      <section class="page-hero">
        <div class="wrap">
          <h1 class="reveal">Experience &amp; Education</h1>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
{tl_cols()}
        </div>
      </section>'''
    return page('Experience | Seohyun Lee', 'Research experience and education of Seohyun Lee: NAVER Cloud, LG AI Research, KAIST, Korea University.', '', root, body)


(SITE / 'index.html').write_text(home())
(SITE / 'pages/publications.html').write_text(publications())
(SITE / 'pages/awards.html').write_text(awards())
(SITE / 'pages/experience.html').write_text(experience())
print('built', len(PUBS), 'pubs')

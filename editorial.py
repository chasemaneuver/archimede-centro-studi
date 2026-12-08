"""Editorial sources -> approved article/event layouts and archive cards (stdlib only)."""
from datetime import date, datetime
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit
import json
from layout import asset_path
import math
import re
import xml.etree.ElementTree as ET

TEMPLATES = {'article.html.in','article-comments.html.in','article-card.html.in',
             'resource-card.html.in','event-page.html.in','event-card.html.in'}
MONTHS = 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre'.split()
STATUSES = {'current':'In corso','past':'Concluso','upcoming':'In arrivo','cancelled':'Annullato'}

def read_records(root, name):
    data = json.loads((root/name).read_text(encoding='utf-8'))
    if not isinstance(data,list): raise ValueError(name + ': atteso un elenco.')
    return data

def date_label(value):
    parsed=date.fromisoformat(value[:10])
    return f'{parsed.day} {MONTHS[parsed.month-1]} {parsed.year}'

def safe_json(value):
    return json.dumps(value,ensure_ascii=False).replace('<','\\u003c').replace('&','\\u0026')

class Words(HTMLParser):
    def __init__(self, html):
        super().__init__();self.text=[];self.feed(html)
    def handle_data(self,text): self.text.append(text)

def word_count(html):
    return len(re.findall(r"\b\w+(?:[’'-]\w+)*\b",' '.join(Words(html).text)))

def body_source(root, record):
    filename=record['contentFile']
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*\.content\.html',filename):
        raise ValueError('Nome del file di contenuto non valido: '+filename)
    return (root/'content'/filename).read_text(encoding='utf-8')

def validate_records(articles, events, root):
    slugs=set();urls=set()
    for kind,records in [('articolo',articles),('evento',events)]:
        for record in records:
            slug=record['slug'];url=record['url']
            if not re.fullmatch(r'[a-z0-9][a-z0-9-]*',slug) or slug in slugs:
                raise ValueError('Slug non valido o duplicato: '+slug)
            if not re.fullmatch(r'[a-z0-9][a-z0-9-]*\.html',url) or url in urls:
                raise ValueError('URL non valido o duplicato: '+url)
            slugs.add(slug);urls.add(url)
            if kind=='articolo' and slug!=url[:-5]:
                raise ValueError('Slug commenti e URL articolo devono coincidere: '+slug)
            if kind=='articolo' and (root/'templates'/(url+'.in')).exists() and (root/'templates'/(url+'.in')).read_text(encoding='utf-8').strip()!='{{articlePage}}':
                raise ValueError('URL articolo già occupato da una pagina: '+url)
            body_source(root,record)
            image=record['image']['path'] if kind=='articolo' else record['image']
            if not re.fullmatch(r'[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|webp|svg|gif)',image) or asset_path(root,image) is None:
                raise ValueError('Immagine editoriale mancante o non valida: '+image)
            if not record['title'].strip(): raise ValueError('Titolo vuoto: '+slug)
            if kind=='articolo':
                if any(not isinstance(record['image'][key],int) or record['image'][key]<=0 for key in ('width','height')):
                    raise ValueError('Dimensioni immagine non valide: '+slug)
                published=datetime.fromisoformat(record['datePublished']);modified=datetime.fromisoformat(record['dateModified'])
                if not published.tzinfo or not modified.tzinfo or modified<published:
                    raise ValueError('Date articolo non coerenti o prive di fuso: '+slug)
                if not isinstance(record['tags'],list) or any(not isinstance(t,str) or not t.strip() for t in record['tags']):
                    raise ValueError('Tag articolo non validi: '+slug)
                if len(record['tags'])!=len(set(record['tags'])): raise ValueError('Tag duplicati: '+slug)
            else:
                end=date.fromisoformat(record['end']) if record.get('end') else None
                if record.get('layout','standard') not in {'standard','existing'}: raise ValueError('Layout evento non valido: '+slug)
                if record.get('status','current') not in STATUSES: raise ValueError('Stato evento non valido: '+slug)
                if end and record.get('startDate') and date.fromisoformat(record['startDate'][:10])>end:
                    raise ValueError('Evento termina prima di iniziare: '+slug)
                for key in ('startDate','endDate'):
                    if record.get(key): datetime.fromisoformat(record[key])
                if record.get('layout','standard')=='existing' and not (root/'templates'/(url+'.in')).is_file():
                    raise ValueError('Modello dedicato mancante: '+url)
    return urls

def prepare(root,config,common,render,articles=None,events=None):
    articles=read_records(root,'articles-data.json') if articles is None else articles
    events=read_records(root,'events-data.json') if events is None else events
    validate_records(articles,events,root)
    base=config['publishing']['baseUrl']
    if not base.startswith('https://') or not base.endswith('/') or urlsplit(base).query or urlsplit(base).fragment:
        raise ValueError('L’URL pubblico deve essere HTTPS e terminare con /.')
    global_values={};pages={};page_values={};cards=[];resource_cards=[];resource_groups={};tags=set()
    def template(name,values): return render((root/'templates'/name).read_text(encoding='utf-8'),values)
    for article in articles:
        image=article['image'];values=dict(common)
        scalars={'slug':article['slug'],'title':article['title'],'titleFirst':article['titleFirst'],
                 'titleEmphasis':article['titleEmphasis'],'seoTitle':article['seoTitle'],
                 'description':article['description'],'summary':article['summary'],
                 'section':article['section'],'url':'./'+article['url'],
                 'date':article['datePublished'][:10],'dateLabel':date_label(article['datePublished']),
                 'author':article['author']['name'],'imageUrl':'./'+image['path'],
                 'imageAbsolute':base+image['path'],'imageAlt':image['alt'],
                 'cardAlt':image.get('cardAlt',image['alt']),'imageWidth':image['width'],'imageHeight':image['height'],
                 'canonical':base+article['url'],'resourceSummary':article.get('resourceSummary',article['summary']),
                 'sidebarDescription':article.get('sidebarDescription','Spunti per continuare a imparare.'),
                 'shareSubject':quote(article['title'],safe=''),
                 'resourceCover':article.get('resourceCover','Imparare a imparare.')}
        chapter=f"Capitolo {article['chapter']}" if article.get('chapter') else ''
        scalars['eyebrow']=article['section']+(' · '+chapter if chapter else '')
        scalars['tagsData']=json.dumps(article['tags'],ensure_ascii=False)
        values.update({'article.'+key:escape(str(value),quote=True) for key,value in scalars.items()})
        values['article.tags']=''.join(f'<a href="./articoli.html?{escape(urlencode({"tag":tag}),quote=True)}">{escape(tag)}</a>' for tag in article['tags'])
        values['article.body']=render(body_source(root,article),values)
        count=word_count(values['article.body']);minutes=max(1,math.ceil(count/200))
        reading=f'{minutes} '+('minuto' if minutes==1 else 'minuti')+' di lettura'
        values['article.readingLabel']=reading
        values['article.cardMeta']=escape(' · '.join(filter(None,[chapter,scalars['dateLabel'],reading])))
        author={'@type':article['author'].get('type','Organization'),'name':article['author']['name']}
        if article['author'].get('url'): author['url']=article['author']['url']
        elif author['@type']=='Organization' and author['name']=='Archimede Centro Studi': author['url']=base
        schema={'@context':'https://schema.org','@type':'BlogPosting','headline':article['seoTitle'],
                'datePublished':article['datePublished'],'dateModified':article['dateModified'],
                'author':author,'publisher':{'@type':'Organization','name':'Archimede Centro Studi',
                'logo':{'@type':'ImageObject','url':base+'logo.svg'}},'image':scalars['imageAbsolute'],
                'mainEntityOfPage':scalars['canonical'],'keywords':article['tags'],
                'articleSection':article['section'],'inLanguage':'it-IT','wordCount':count,'timeRequired':f'PT{minutes}M'}
        values['article.schema']=safe_json(schema)
        values['article.comments']=template('article-comments.html.in',values) if article.get('comments',False) else ''
        values['article.commentScripts']='<script src="./comments-config.js?v=20261007b" defer></script><script src="./article-comments.js?v=20261008privacy" defer></script>' if article.get('comments',False) else ''
        page=template('article.html.in',values);pages[article['url']]=page
        page_values[article['url']]={'articlePage':page}
        cards.append(template('article-card.html.in',values));tags.update(article['tags'])
        if article.get('featuredInResources'):
            card=template('resource-card.html.in',values)
            resource_cards.append(card)
            group=resource_groups.setdefault(article['section'],{'id':'guida-'+article['slug'],'cards':[]})
            group['cards'].append(card)
    global_values['archive.articleCards']=''.join(cards)
    global_values['archive.resourceCards']=''.join(resource_cards)
    guides=[]
    for section,group in resource_groups.items():
        track=escape(group['id'],quote=True);title=escape(section)
        guides.append('<section class="resource-guide" aria-labelledby="'+track+'-title"><h3 id="'+track+'-title">'+title+'</h3>'
            '<div class="guide-gallery" role="region" aria-roledescription="galleria" aria-label="Capitoli: '+escape(section,quote=True)+'">'
            '<div class="guide-track" id="'+track+'" tabindex="0">'+''.join(group['cards'])+'</div>'
            '<div class="guide-controls" hidden><button type="button" class="guide-prev" aria-label="Capitolo precedente" aria-controls="'+track+'"><span aria-hidden="true">←</span></button>'
            '<span class="guide-position" aria-live="polite" aria-atomic="true">Capitolo 1</span>'
            '<button type="button" class="guide-next" aria-label="Capitolo successivo" aria-controls="'+track+'"><span aria-hidden="true">→</span></button></div></div></section>')
    global_values['archive.resourceGuides']='<div class="resource-guides">'+''.join(guides)+'</div>'
    global_values['archive.articleFilters']='<button data-tag="" aria-pressed="true">Tutti</button>'+''.join(f'<button data-tag="{escape(tag,quote=True)}" aria-pressed="false">{escape(tag)}</button>' for tag in sorted(tags))
    current=[];past=[];lab_cards=[];resource_events=[];home_banners=[];event_tags=set()
    for event in events:
        values=dict(common);status=event.get('status','current')
        scalars=dict(event,url='./'+event['url'],imageUrl='./'+event['image'],imageAbsolute=base+event['image'],
                     canonical=base+event['url'],end=event.get('end',''),endLabel=date_label(event['end']) if event.get('end') else event.get('periodLabel','Iniziativa continuativa'),status=status,statusLabel=STATUSES[status])
        scalars.setdefault('description',event['desc']);scalars.setdefault('intro',event['desc'])
        scalars.setdefault('eyebrow','Un’occasione per crescere');scalars.setdefault('titleFirst',event['title']);scalars.setdefault('titleEmphasis','Insieme.')
        values.update({'event.'+key:escape(str(value),quote=True) for key,value in scalars.items() if isinstance(value,(str,int,float))})
        tags=event.get('tags',[])
        if not isinstance(tags,list) or any(not isinstance(tag,str) or not tag.strip() for tag in tags): raise ValueError('Tag evento non validi.')
        event_tags.update(tags)
        values['event.endAttribute']=' data-end="'+escape(event['end'],quote=True)+'"' if event.get('end') else ''
        values['event.period']='Conclusione: <time datetime="'+escape(event['end'],quote=True)+'">'+values['event.endLabel']+'</time>' if event.get('end') else values['event.endLabel']
        values['event.imageAttributes']=' width="'+str(event['imageWidth'])+'" height="'+str(event['imageHeight'])+'"' if event.get('imageWidth') and event.get('imageHeight') else ''
        values['event.imageAlt']=escape(event.get('imageAlt',event['title']),quote=True)
        cover = ('<figure class="article-image"><a href="'+values['event.imageUrl']+'"><img src="'+
                 values['event.imageUrl']+'" alt="'+values['event.imageAlt']+'"'+values['event.imageAttributes']+'></a></figure>')
        cover_in_heading = event.get('coverInHeading', False)
        values['event.headingClass'] = ' event-heading--with-cover' if cover_in_heading else ''
        values['event.headingCover'] = cover if cover_in_heading else ''
        values['event.bodyCover'] = '' if cover_in_heading else cover
        heading_image = event.get('headingImage')
        if heading_image:
            if asset_path(root,heading_image) is None:
                raise ValueError('Immagine di apertura mancante: '+heading_image)
            values['event.headingClass'] = ' event-heading--with-cover'
            values['event.headingCover'] = (
                '<figure class="article-image"><img src="./'+escape(heading_image,quote=True)+
                '" width="'+str(event['headingImageWidth'])+'" height="'+str(event['headingImageHeight'])+
                '" alt="'+escape(event['headingImageAlt'],quote=True)+'"></figure>'
            )
        values['event.initiativeLinks'] = ''.join(
            '<a href="./'+escape(other['url'],quote=True)+'"'+
            (' aria-current="page"' if other['url']==event['url'] else '')+
            '>'+escape(other['title'])+' ↗</a>'
            for other in events if other.get('status','current') not in ('past','cancelled')
        )
        values['event.tagsData']=escape(json.dumps(tags,ensure_ascii=False),quote=True)
        values['event.tags']=''.join(f'<a href="./eventi.html?{escape(urlencode({"tag":tag}),quote=True)}">{escape(tag)}</a>' for tag in tags)
        values['event.body']=render(body_source(root,event),values)
        closing_file=event.get('closingFile')
        values['event.closing']=render(body_source(root,dict(event,contentFile=closing_file)),values) if closing_file else ''
        schema={'@context':'https://schema.org','@type':'WebPage','name':event.get('structuredName',event['title']),
                'url':scalars['canonical'],'description':event.get('structuredDescription',scalars['description']),'inLanguage':'it-IT'}
        # An end date alone (e.g. a voucher programme) does not establish a dated Event.
        if event.get('startDate') and event.get('location'):
            schema={'@context':'https://schema.org','@type':'Event','name':event['title'],'url':scalars['canonical'],
                    'description':scalars['description'],'image':scalars['imageAbsolute'],'startDate':event['startDate'],
                    'location':event['location'],
                    'eventStatus':'https://schema.org/EventCancelled' if status=='cancelled' else 'https://schema.org/EventScheduled',
                    'organizer':{'@type':'Organization','name':'Archimede Centro Studi','url':base}}
        if schema['@type']=='Event' and (event.get('endDate') or event.get('end')):
            schema['endDate']=event.get('endDate') or event['end']
        values['event.schema']=safe_json(schema)
        registration=render(event.get('registrationUrl',''),common)
        if registration and not registration.startswith(('https://','mailto:')): raise ValueError('Link iscrizioni non ammesso.')
        values['event.registration']=f'<a class="button primary" href="{escape(registration,quote=True)}">'+escape(event.get('registrationLabel','Iscriviti o chiedi informazioni'))+' ↗</a>' if registration and status not in ('past','cancelled') else ''
        values['event.bodyRegistration'] = '' if closing_file else values['event.registration']
        if event.get('layout','standard')=='existing': page_values[event['url']]=values
        else:
            if (root/'templates'/(event['url']+'.in')).exists(): raise ValueError('URL evento standard già occupato: '+event['url'])
            pages[event['url']]=template('event-page.html.in',values)
        if event.get('featuredInHome') and status not in ('past','cancelled'):
            photo=event.get('homeImage','aula-verde-sfondo.webp')
            if not re.fullmatch(r'[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|webp)',photo) or asset_path(root,photo) is None:
                raise ValueError('Foto del banner iniziativa mancante o non valida.')
            home_banners.append('<article class="initiative-banner" role="group" aria-roledescription="diapositiva" aria-label="'+escape(event['title'],quote=True)+'">'
                '<img class="initiative-photo" width="1280" height="720" src="./'+escape(photo,quote=True)+'" alt="" aria-hidden="true" loading="lazy">'
                '<div class="initiative-copy"><span class="initiative-label">'+escape(event.get('homeEyebrow','Iniziativa in corso'))+'</span>'
                '<h2>'+escape(event.get('homeTitle',event['title']))+'</h2><p>'+escape(event.get('homeSummary',event['desc']))+'</p></div>'
                '<a class="button initiative-cta" href="'+values['event.url']+'">'+escape(event.get('homeCta','Scopri l’iniziativa'))+' <span aria-hidden="true">↗</span></a></article>')
        if event.get('featuredInResources') and status not in ('past','cancelled'):
            resource_events.append('<section class="section program-tint" id="'+escape(event['slug'],quote=True)+'"><div class="wrap program-split"><div><span class="eyebrow">Il sapere si condivide</span><h2>'+values['event.title']+'</h2><p>'+values['event.desc']+'</p><p>Un’iniziativa sociale aperta a tutti, anche per più domeniche. Sono escluse le materie universitarie. Orari e durata si concordano con la segreteria.</p><a class="button primary" href="'+values['event.url']+'">Scopri le domeniche gratuite <span aria-hidden="true">↗</span></a></div><a href="'+values['event.url']+'" aria-label="Scopri le domeniche gratuite"><img src="./'+escape(event['image'],quote=True)+'" width="'+str(event['imageWidth'])+'" height="'+str(event['imageHeight'])+'" loading="lazy" alt="'+escape(event['imageAlt'],quote=True)+'" style="display:block;width:100%;max-width:420px;height:auto;margin:auto;border-radius:18px"></a></div></section>')
        card=template('event-card.html.in',values)
        (past if status in ('past','cancelled') else current).append(card)
        if event.get('featuredInLabs') and status not in ('past','cancelled'):
            lab_cards.append('<article class="program-card"><span class="eyebrow">'+values['event.statusLabel']+
                '</span><h3>'+values['event.title']+'</h3><p>'+values['event.desc']+
                '</p><p class="program-note">'+values['event.period']+
                '</p><a class="text-link" href="'+values['event.url']+'">Scopri il laboratorio ↗</a></article>')
    global_values.update({'archive.homeBanners':'<section class="wrap home-initiatives" id="iniziative" aria-label="Iniziative in corso" aria-roledescription="carosello"><div class="initiative-shell"><div class="initiative-track" id="iniziative-track" tabindex="0">'+''.join(home_banners)+'</div><span class="slide-clock" aria-hidden="true"><i></i></span><div class="initiative-controls" hidden><button type="button" class="initiative-prev" aria-label="Iniziativa precedente" aria-controls="iniziative-track">←</button><span class="initiative-position" aria-live="off">1 / '+str(len(home_banners))+'</span><button type="button" class="initiative-next" aria-label="Iniziativa successiva" aria-controls="iniziative-track">→</button><button type="button" class="initiative-pause" aria-pressed="false">Pausa</button></div></div><p class="initiative-announcement" aria-live="polite" aria-atomic="true"></p></section>' if home_banners else '',
                          'archive.resourceEvents':''.join(resource_events),'archive.currentEvents':''.join(current),'archive.pastEvents':''.join(past),
                          'archive.pastEmptyHidden':' hidden' if past else '',
                          'archive.labEvents':'<section class="section" id="laboratori-in-corso"><div class="wrap program-split"><div><span class="eyebrow">Ci vediamo in laboratorio</span><h2>Nuove idee,<br><em>da vivere insieme.</em></h2></div><div class="program-grid" style="grid-template-columns:1fr;margin-top:0">'+''.join(lab_cards)+'</div></div></section>' if lab_cards else '',
                          'archive.eventFilters':'<div class="archive-filters" aria-label="Filtra gli eventi per tag"><button data-tag="" aria-pressed="true">Tutti</button>'+''.join(f'<button data-tag="{escape(tag,quote=True)}" aria-pressed="false">{escape(tag)}</button>' for tag in sorted(event_tags))+'</div>' if event_tags else ''})
    return pages,page_values,global_values

def sitemap(root,output,config,articles,events):
    namespace='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',namespace)
    previous=ET.fromstring((root/'sitemap.xml').read_text(encoding='utf-8'))
    dates={(urlsplit(node.find('{'+namespace+'}loc').text).path.rsplit('/',1)[-1] or 'index.html'):node.find('{'+namespace+'}lastmod').text
           for node in previous if node.find('{'+namespace+'}lastmod') is not None}
    dates.update({a['url']:a['dateModified'][:10] for a in articles})
    dates.update({e['url']:e['dateModified'][:10] for e in events if e.get('dateModified')})
    xml=ET.Element('{'+namespace+'}urlset')
    for name in sorted(n for n in output if n.endswith('.html')):
        url=ET.SubElement(xml,'{'+namespace+'}url');ET.SubElement(url,'{'+namespace+'}loc').text=config['publishing']['baseUrl']+('' if name == 'index.html' else name)
        if name in dates: ET.SubElement(url,'{'+namespace+'}lastmod').text=dates[name]
    return '<?xml version="1.0" encoding="UTF-8"?>'+ET.tostring(xml,encoding='unicode')+'\n'

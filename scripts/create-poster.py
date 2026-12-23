"""Revise the owner's reference poster using the website's shared conference facts.

Requires Node/sharp and scripts/poster-requirements.txt. Poppler must be on PATH,
or supplied with --poppler-bin. Original source logos are never modified.
"""
import argparse
import hashlib
import io
import json
import shutil
import subprocess
from pathlib import Path

from fontTools.ttLib import TTFont as FontToolsFont
from PIL import Image
from pypdf import PdfReader
from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib.colors import HexColor, Color, white
from reportlab.lib.pagesizes import A3
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
import zxingcpp
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/pdf'
TMP = ROOT / 'tmp/pdfs'
W, H = A3
NAVY, BLUE, TEAL = map(HexColor, ['#14354D', '#07547C', '#079AB7'])
INK, MUTED = map(HexColor, ['#173A50', '#48616F'])
MARGIN = 54
WIDTH = W - 2 * MARGIN


def run(args):
    return subprocess.check_output([str(a) for a in args], cwd=ROOT, text=True, encoding='utf8').strip()


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def plain(text):
    return text.replace('\u2013', '-').replace('\u2014', '-').replace('\u2011', '-')


def font_setup():
    for weight, name in [('400', 'Inter'), ('600', 'Inter-Semibold'), ('700', 'Inter-Bold')]:
        source = ROOT / f'node_modules/@fontsource/inter/files/inter-latin-{weight}-normal.woff'
        font = FontToolsFont(source, recalcTimestamp=False)
        font.flavor = None
        target = TMP / f'inter-{weight}.ttf'
        font.save(target)
        pdfmetrics.registerFont(TTFont(name, str(target)))


def lines(text, font, size, max_width):
    result = []
    current = ''
    for word in plain(text).split():
        candidate = f'{current} {word}'.strip()
        if current and pdfmetrics.stringWidth(candidate, font, size) > max_width:
            result.append(current)
            current = word
        else:
            current = candidate
    if current:
        result.append(current)
    return result


def text(c, value, x, baseline, size, font='Inter', color=INK, max_width=WIDTH):
    value = plain(value)
    assert pdfmetrics.stringWidth(value, font, size) <= max_width + .1, f'Text too wide: {value}'
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(x, H - baseline, value)


def label(c, value, x, baseline, color=BLUE, size=12):
    c.saveState()
    obj = c.beginText(x, H - baseline)
    obj.setFont('Inter-Semibold', size)
    obj.setFillColor(color)
    obj.setCharSpace(1.25)
    obj.textLine(value)
    c.drawText(obj)
    c.restoreState()


def image_contain(c, path, x, top, width, height):
    image = Image.open(path)
    ratio = min(width / image.width, height / image.height)
    iw, ih = image.width * ratio, image.height * ratio
    c.drawImage(ImageReader(image), x + (width-iw)/2, H-top-height+(height-ih)/2, iw, ih, mask='auto')


def image_cover(c, path, x, top, width, height, vertical_focus=.66):
    image = Image.open(path)
    ratio = max(width / image.width, height / image.height)
    iw, ih = image.width * ratio, image.height * ratio
    c.saveState()
    clip = c.beginPath()
    clip.rect(x, H-top-height, width, height)
    c.clipPath(clip, stroke=0)
    c.drawImage(ImageReader(image), x-(iw-width)/2, H-top-height-(ih-height)*(1-vertical_focus), iw, ih)
    c.restoreState()


def prepare_logo(path):
    if path.suffix.lower() != '.svg':
        return path
    target = TMP / f'{path.stem}-poster.png'
    js = "import sharp from 'sharp';await sharp(process.argv[1],{density:600}).resize(1000,1000,{fit:'inside'}).png().toFile(process.argv[2]);"
    run(['node', '--input-type=module', '-e', js, path, target])
    return target


def draw_qr(c, url, x, top, size):
    c.setFillColor(white)
    c.rect(x, H-top-size, size, size, fill=1, stroke=0)
    widget = QrCodeWidget(url, barLevel='M', barBorder=4)
    x0, y0, x1, y1 = widget.getBounds()
    drawing = Drawing(size, size, transform=[size/(x1-x0), 0, 0, size/(y1-y0), 0, 0])
    drawing.add(widget)
    renderPDF.draw(drawing, c, x, H-top-size)
    c.linkURL(url, (x, H-top-size, x+size, H-top), relative=0, thickness=0)


def create_pdf(facts, output, source):
    """Preserve the supplied photo and logos; synchronize the scientific topic grid."""
    global W, H
    target_w, target_h = A3
    document = fitz.open(source)
    assert len(document) == 1, 'Review a changed reference layout before generation.'
    page = document[0]
    assert abs(page.rect.width-1190.25) < 1 and abs(page.rect.height-1683.75) < 1
    W, H = page.rect.width, page.rect.height
    # The title and institution row have raster duplicates beneath live text.
    # Remove only these named image instances; keep the photograph and all icons.
    replacements = {'X26'} if facts['useReferenceLogos'] else {'X26', 'X65', 'X63'}
    old_images = {image[7]:image[0] for image in page.get_images()}
    assert replacements <= old_images.keys(), 'Reference image structure changed; review it first.'
    for name in replacements:
        page.delete_image(old_images[name])
    for rect in [fitz.Rect(75, 270, 805, 552), fitz.Rect(650, 590, 1120, 705)]:
        page.add_redact_annot(rect, fill=None, cross_out=False)
    page.apply_redactions(images=0, graphics=0, text=0)
    # Remove the old location underline that would cross the new venue line.
    page.add_redact_annot(fitz.Rect(873,653,1109,657),fill=None,cross_out=False)
    page.apply_redactions(images=0,graphics=1,text=1)

    # The December 17 review replaces nine topics with eleven. Remove the old
    # searchable text and icon images before drawing the updated grid.
    page.add_redact_annot(fitz.Rect(77,932,1116,1628),fill=(.035,.18,.32),cross_out=False)
    page.apply_redactions(images=2,graphics=0,text=0)

    overlay = io.BytesIO()
    c = canvas.Canvas(overlay, pagesize=(W,H), pageCompression=1, invariant=1)
    # New theme occupies the previously open sky; the introduction stays.
    theme_lines=lines(facts['theme'], 'Inter-Semibold', 29, 705)
    assert len(theme_lines) <= 3
    theme_top=52
    theme_first_baseline=98+(26 if facts['themeHeading'] else 0)
    theme_bottom=theme_first_baseline+(len(theme_lines)-1)*36+28
    if facts['themeStatus']:
        theme_bottom+=32
    c.saveState()
    c.setFillColor(Color(.025, .16, .27, alpha=.88))
    c.roundRect(82, H-theme_bottom, 755, theme_bottom-theme_top, 14, fill=1, stroke=0)
    c.restoreState()
    if facts['themeHeading']:
        label(c,facts['themeHeading'].upper(),107,theme_top+26,HexColor('#A6EEFA'),13)
    for index,line in enumerate(theme_lines):
        text(c, line, 107, theme_first_baseline+index*36, 29, 'Inter-Semibold', white, 705)
    if facts['themeStatus']:
        text(c, facts['themeStatus'], 107, theme_bottom-20, 12.5, 'Inter', white, 705)

    assert facts['name'] == 'The 14th Asian-Pacific Conference on Biomechanics'
    text(c, 'The 14th Asian-Pacific', 87.9, 332, 48, 'Inter-Bold', white, 900)
    text(c, 'Conference on Biomechanics', 87.9, 395, 48, 'Inter-Bold', white, 960)
    text(c, f"({facts['abbreviation']})", 87.9, 487, 53, 'Inter-Bold', white, 900)

    # Retain the reference APAB / ITB / FTMD logo strip without added institution text.
    assert facts['useReferenceLogos'], 'This poster revision uses the original reference logo strip.'

    def right(value, baseline, size, font='Inter'):
        width=pdfmetrics.stringWidth(plain(value),font,size)
        text(c,value,1110-width,baseline,size,font,white,560)
    right(facts['dateLabel'], 631, 36, 'Inter-Bold')
    right(facts['venueShortName'], 664, 23, 'Inter-Semibold')
    collection=facts['venueName'].replace(facts['venueShortName'],'',1).lstrip(' -\u2013')
    right(' | '.join(part for part in [collection,facts['location']] if part), 692, 18)

    label(c,'SCIENTIFIC TOPICS',98,961,white,18)
    card_width,card_height,gap=326,142,18
    for index,topic in enumerate(facts['topics']):
        row,column=divmod(index,3)
        # Center the final pair instead of leaving an isolated empty column.
        offset=(card_width+gap)/2 if row==3 and len(facts['topics'])==11 else 0
        x,top=98+column*(card_width+gap)+offset,982+row*(card_height+gap)
        c.setFillColor(HexColor('#082B4D'))
        c.setStrokeColor(HexColor('#8BC6D8'))
        c.setLineWidth(1.5)
        c.roundRect(x,H-top-card_height,card_width,card_height,14,fill=1,stroke=1)
        text(c,f'{index+1:02d}',x+18,top+30,15,'Inter-Semibold',HexColor('#A6EEFA'),card_width-36)
        topic_lines=lines(topic,'Inter-Semibold',21,card_width-36)
        assert len(topic_lines)<=3, f'Topic heading too long: {topic}'
        for line_index,line in enumerate(topic_lines):
            text(c,line,x+18,top+64+line_index*27,21,'Inter-Semibold',white,card_width-36)
    if facts['topicsStatus']:
        text(c,facts['topicsStatus'],83.5,924,12.5,'Inter',white,1025)

    draw_qr(c, facts['websiteUrl'], 1065, 65, 106)
    text(c, 'SCAN WEBSITE', 1071, 193, 10.5, 'Inter-Semibold', NAVY, 112)
    website=facts['websiteUrl'].removeprefix('https://').rstrip('/')
    website_width=pdfmetrics.stringWidth(website,'Inter-Semibold',28)
    text(c,website,(W-website_width)/2,1663,28,'Inter-Semibold',white,1000)
    c.showPage()
    c.save()
    edits=fitz.open(stream=overlay.getvalue(),filetype='pdf')
    page.show_pdf_page(page.rect,edits,0)
    # show_pdf_page preserves source vectors and embedded fonts; scale proportionally.
    result=fitz.open()
    destination=result.new_page(width=target_w,height=target_h)
    destination.draw_rect(destination.rect,color=None,fill=(.08,.12,.27))
    destination.show_pdf_page(destination.rect,document,0)
    destination.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(265,1152,580,1188),'uri':facts['websiteUrl']})
    destination.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(752,44,830,124),'uri':facts['websiteUrl']})
    result.set_metadata({'title':f"{facts['abbreviation']} - Updated Conference Poster",'author':facts['host'],'subject':facts['name'],'creator':'AP Biomech 2027 reference poster revision'})
    result.save(output,garbage=4,deflate=True)
    result.close()
    document.close()
    W,H=target_w,target_h


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--poppler-bin', type=Path)
    parser.add_argument('--source', type=Path, required=True, help='Owner-supplied AP Biomech2027updated.pdf')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    facts = json.loads(run(['node', 'scripts/poster-facts.mjs']))
    assert facts['websiteUrl'].startswith('https://')
    font_setup()
    basename='AP-Biomech-2027-Poster-Updated-A3'
    pdf = OUT/f'{basename}.pdf'
    create_pdf(facts, pdf, args.source)
    pdftoppm = args.poppler_bin/'pdftoppm.exe' if args.poppler_bin else shutil.which('pdftoppm')
    if not pdftoppm:
        raise RuntimeError('Poppler pdftoppm is needed to render and validate the poster.')
    run([pdftoppm, '-singlefile', '-r', '300', '-jpeg', '-jpegopt', 'quality=96', pdf, OUT/basename])
    jpeg = OUT/f'{basename}.jpg'
    run([pdftoppm, '-singlefile', '-r', '96', '-png', pdf, TMP/'AP-Biomech-2027-Poster-preview'])

    reader = PdfReader(pdf)
    assert len(reader.pages) == 1
    page = reader.pages[0]
    extracted = ' '.join(page.extract_text().split())
    for field in ['name', 'abbreviation', 'dateLabel', 'venueShortName', 'theme']:
        assert plain(facts[field]) in extracted, f'PDF missing {field}'
    assert facts['location'] in extracted
    assert facts['venueName'].replace(facts['venueShortName'],'',1).lstrip(' -\u2013') in extracted
    assert 'AP BIOMECH 2027' not in extracted, 'Old title remains in PDF text.'
    for heading in facts['topics']:
        assert plain(heading) in extracted, f'Current topic missing: {heading}'
    assert 'Handwritten Collection' not in extracted
    for old_heading in ['Gait, Kinesiology & Wearables','Medical Innovation & Technology','AI, ML & Sensor Data']:
        assert old_heading not in extracted, f'Superseded topic remains: {old_heading}'
    if facts['themeStatus']:
        assert facts['themeStatus'] in extracted
    else:
        assert 'Pending final approval' not in extracted
    if not facts['themeHeading']:
        assert 'PROPOSED CONFERENCE THEME' not in extracted.upper()
    if facts['useReferenceLogos']:
        assert facts['host'] not in extracted
        assert facts['faculty'] not in extracted
    assert abs(float(page.mediabox.width)-W) < 1 and abs(float(page.mediabox.height)-H) < 1
    qr_results = zxingcpp.read_barcodes(Image.open(jpeg))
    assert any(code.text == facts['websiteUrl'] for code in qr_results), 'QR did not decode to the approved website.'
    links = [a.get_object().get('/A', {}).get('/URI') for a in page.get('/Annots', [])]
    assert facts['websiteUrl'] in links, 'PDF website link missing.'
    with Image.open(jpeg) as rendered:
        assert rendered.width >= 3508 and rendered.height >= 4961
        size = rendered.size
        preview = rendered.copy()
        preview.thumbnail((724, 1024))
        preview_path = ROOT/'public'/facts['outputs']['preview']
        preview_path.parent.mkdir(parents=True, exist_ok=True)
        preview.save(preview_path, quality=90, optimize=True)
    for source, key in [(pdf, 'pdf'), (jpeg, 'jpeg')]:
        target = ROOT/'public'/facts['outputs'][key]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    manifest = {
        'facts': facts,
        'referenceDocument': {'name':args.source.name,'sha256':digest(args.source)},
        'format': 'A3 portrait, 297 x 420 mm',
        'jpegPixels': size,
        'jpegDpi': 300,
        'qrVerifiedUrl': facts['websiteUrl'],
        'files': {key: {'path': facts['outputs'][key], 'sha256': digest(ROOT/'public'/facts['outputs'][key])} for key in ['pdf','jpeg','preview']},
        'sourceAssets': {logo['image']:digest(ROOT/'public'/logo['image']) for logo in facts['logos']}
    }
    (ROOT/'src/generated/poster.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n', encoding='utf8', newline='\n')
    print(json.dumps({'pdf': str(pdf), 'jpeg':str(jpeg), 'jpegPixels':size, 'qrVerifiedUrl':facts['websiteUrl'], 'textValidation':'passed'}, indent=2))


if __name__ == '__main__':
    main()

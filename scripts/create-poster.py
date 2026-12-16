"""Create and validate the A3 conference poster from the website's shared facts.

Requires Node/sharp and scripts/poster-requirements.txt. Poppler must be on PATH,
or supplied with --poppler-bin. Original source logos are never modified.
"""
import argparse
import hashlib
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


def create_pdf(facts, output):
    c = canvas.Canvas(str(output), pagesize=A3, pageCompression=1, invariant=1)
    c.setTitle(f"{facts['abbreviation']} - Conference Poster")
    c.setAuthor(facts['host'])
    c.setSubject(f"{facts['name']} | {facts['dateLabel']} | {facts['venueName']} | {facts['theme']}")
    c.setCreator('AP Biomech 2027 - website-synchronised publicity')
    c.setFillColor(white)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(TEAL)
    c.rect(0, H-5, W, 5, fill=1, stroke=0)

    # Original marks on a white band, separate from the venue photograph.
    for index, logo in enumerate(facts['logos']):
        image_contain(c, prepare_logo(ROOT/'public'/logo['image']), MARGIN+index*82, 29, 64, 64)
    text(c, 'HOSTED BY', 340, 36, 10.5, 'Inter-Semibold', MUTED, 445)
    text(c, facts['host'], 340, 62, 19.5, 'Inter-Semibold', INK, 445)
    for index, line in enumerate(lines(facts['faculty'], 'Inter', 12.5, 440)):
        text(c, line, 340, 83+index*16, 12.5, max_width=440)

    c.setFillColor(NAVY)
    c.rect(0, H-356, W, 238, fill=1, stroke=0)
    text(c, 'The 14th Asian-Pacific', MARGIN, 164, 30, 'Inter-Semibold', white)
    text(c, 'Conference on Biomechanics', MARGIN, 210, 36, 'Inter-Semibold', white)
    # Assert the display lines still represent the central formal title exactly.
    assert 'The 14th Asian-Pacific Conference on Biomechanics' == facts['name']
    text(c, facts['abbreviation'], MARGIN, 281, 58, 'Inter-Bold', white)
    c.setStrokeColor(TEAL)
    c.setLineWidth(3)
    c.line(MARGIN, H-304, MARGIN+54, H-304)
    text(c, facts['dateLabel'], MARGIN, 333, 27, 'Inter-Semibold', white)
    location_width = pdfmetrics.stringWidth(facts['location'].upper(), 'Inter-Semibold', 15)
    text(c, facts['location'].upper(), W-MARGIN-location_width, 331, 15, 'Inter-Semibold', white)

    # This is the same venue photograph used on the website.
    photo = ROOT/'public'/facts['photo']
    image_cover(c, photo, 0, 356, W, 310)
    c.saveState()
    c.setFillColor(Color(0.035, .16, .23, alpha=.88))
    c.rect(0, H-666, W, 78, fill=1, stroke=0)
    c.restoreState()
    label(c, 'CONFERENCE VENUE', MARGIN, 610, HexColor('#83E0ED'), 10.5)
    text(c, facts['venueName'], MARGIN, 642, 22, 'Inter-Semibold', white)

    label(c, 'CONFERENCE THEME' if facts['themeApproved'] else 'PROPOSED CONFERENCE THEME', MARGIN, 705, BLUE, 12)
    theme_lines = lines(facts['theme'], 'Inter-Semibold', 31, WIDTH-15)
    assert len(theme_lines) <= 3, 'Theme no longer fits the poster; review the layout.'
    for index, line in enumerate(theme_lines):
        text(c, line, MARGIN, 754+index*40, 31, 'Inter-Semibold', INK)
    if facts['themeStatus']:
        text(c, facts['themeStatus'], MARGIN, 864, 12.5, 'Inter', MUTED)
    c.setStrokeColor(HexColor('#D4E3EB'))
    c.setLineWidth(.7)
    c.line(MARGIN, H-889, W-MARGIN, H-889)
    text(c, 'Researchers  |  Engineers  |  Clinicians  |  Industry professionals', MARGIN, 920, 15, 'Inter', MUTED)

    c.setFillColor(NAVY)
    c.rect(0, 0, W, H-949, fill=1, stroke=0)
    label(c, 'CONFERENCE WEBSITE', MARGIN, 991, HexColor('#83E0ED'), 12)
    website = facts['websiteUrl'].removeprefix('https://').removeprefix('http://').rstrip('/')
    text(c, website, MARGIN, 1037, 32, 'Inter-Semibold', white, 560)
    text(c, 'Programme, submission and', MARGIN, 1077, 16, 'Inter', white, 530)
    text(c, 'registration updates', MARGIN, 1102, 16, 'Inter', white, 530)
    c.linkURL(facts['websiteUrl'], (MARGIN, H-1046, MARGIN+560, H-1007), relative=0, thickness=0)
    draw_qr(c, facts['websiteUrl'], W-MARGIN-128, 981, 128)
    text(c, 'SCAN FOR DETAILS', W-MARGIN-122, 1133, 10.2, 'Inter-Semibold', white, 128)
    c.showPage()
    c.save()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--poppler-bin', type=Path)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    facts = json.loads(run(['node', 'scripts/poster-facts.mjs']))
    assert facts['websiteUrl'].startswith('https://')
    font_setup()
    pdf = OUT/'AP-Biomech-2027-Poster-A3.pdf'
    create_pdf(facts, pdf)
    pdftoppm = args.poppler_bin/'pdftoppm.exe' if args.poppler_bin else shutil.which('pdftoppm')
    if not pdftoppm:
        raise RuntimeError('Poppler pdftoppm is needed to render and validate the poster.')
    run([pdftoppm, '-singlefile', '-r', '300', '-jpeg', '-jpegopt', 'quality=96', pdf, OUT/'AP-Biomech-2027-Poster-A3'])
    jpeg = OUT/'AP-Biomech-2027-Poster-A3.jpg'
    run([pdftoppm, '-singlefile', '-r', '96', '-png', pdf, TMP/'AP-Biomech-2027-Poster-preview'])

    reader = PdfReader(pdf)
    assert len(reader.pages) == 1
    page = reader.pages[0]
    extracted = ' '.join(page.extract_text().split())
    for field in ['name', 'abbreviation', 'dateLabel', 'venueName', 'theme']:
        assert plain(facts[field]) in extracted, f'PDF missing {field}'
    assert facts['themeApproved'] or facts['themeStatus'] in extracted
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
        'format': 'A3 portrait, 297 x 420 mm',
        'jpegPixels': size,
        'jpegDpi': 300,
        'qrVerifiedUrl': facts['websiteUrl'],
        'files': {key: {'path': facts['outputs'][key], 'sha256': digest(ROOT/'public'/facts['outputs'][key])} for key in ['pdf','jpeg','preview']},
        'sourceAssets': {asset:digest(ROOT/'public'/asset) for asset in [facts['photo'], *[logo['image'] for logo in facts['logos']]]}
    }
    (ROOT/'src/generated/poster.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n', encoding='utf8', newline='\n')
    print(json.dumps({'pdf': str(pdf), 'jpeg':str(jpeg), 'jpegPixels':size, 'qrVerifiedUrl':facts['websiteUrl'], 'textValidation':'passed'}, indent=2))


if __name__ == '__main__':
    main()

"""Render the channel artwork or make a new 16:9 thumbnail with Pillow."""

from argparse import ArgumentParser
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
INK = "#151210"
PAPER = "#f7eee3"
AMBER = "#ffad61"


def font(size, weight):
    typeface = ImageFont.truetype(str(HERE / "Geist.ttf"), size)
    typeface.set_variation_by_axes([weight])
    return typeface


def mark(canvas, x, y, size, color):
    draw = ImageDraw.Draw(canvas)
    width = round(size * 0.093)

    def stroke(points):
        coordinates = [(round(x + u * size), round(y + v * size)) for u, v in points]
        draw.line(coordinates, fill=color, width=width, joint="curve")
        radius = width / 2
        for px, py in coordinates:
            draw.ellipse((px - radius, py - radius, px + radius, py + radius), fill=color)

    stroke([(0.18, 0.72), (0.42, 0.25), (0.65, 0.72)])
    stroke([(0.28, 0.53), (0.82, 0.53)])
    stroke([(0.82, 0.25), (0.82, 0.72)])


def artwork(size, source=None):
    with Image.open(source or HERE / "artwork.webp") as image:
        result = ImageOps.fit(image.convert("RGB"), size)
    width, height = size
    opacity = Image.new("L", (width, 1))
    opacity.putdata([round(255 * max(0, 0.76 - 0.83 * x / width)) for x in range(width)])
    return Image.composite(
        Image.new("RGB", size, INK), result, opacity.resize((width, height))
    )


def banner():
    gradient = Image.linear_gradient("L").transpose(Image.Transpose.ROTATE_90)
    image = ImageOps.colorize(gradient, black=INK, white="#2c2019").resize((2560, 1440))
    draw = ImageDraw.Draw(image)
    mark(image, 574, 621, 198, AMBER)
    draw.line((805, 625, 805, 814), fill="#715849", width=2)
    draw.text((862, 650), "Anthony Humphreys", font=font(104, 730), fill=PAPER, anchor="lt")
    draw.text(
        (868, 765), "AI, developer tools & building software",
        font=font(45, 550), fill="#deccba", anchor="lt",
    )
    image.save(HERE / "youtube-banner.jpg", quality=94, optimize=True)


def avatar():
    image = Image.new("RGB", (800, 800), INK)
    mark(image, 144, 144, 512, AMBER)
    image.save(HERE / "youtube-avatar.png", optimize=True)
    image.resize((192, 192), Image.Resampling.LANCZOS).save(HERE / "site-icon.png", optimize=True)


def watermark():
    image = Image.new("RGBA", (640, 640), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((54, 54, 586, 586), radius=100, fill=(21, 18, 16, 222))
    mark(image, 108, 108, 424, AMBER)
    image.resize((160, 160), Image.Resampling.LANCZOS).save(
        HERE / "youtube-watermark.png", optimize=True
    )


def thumbnail(topic, headline, output, source=None):
    image = artwork((1280, 720), source)
    # Use the same reading area for the default image and custom episode artwork.
    shade = Image.new("L", (1280, 1))
    shade.putdata([round(205 * max(0, (1 - x / 940))) for x in range(1280)])
    image = Image.composite(Image.new("RGB", image.size, INK), image, shade.resize(image.size))
    draw = ImageDraw.Draw(image)
    mark(image, 60, 45, 86, AMBER)

    topic_font = font(30, 630)
    if draw.textlength(topic, font=topic_font) > 1100:
        raise ValueError("Shorten the topic label.")
    draw.text((70, 177), topic, font=topic_font, fill=AMBER, anchor="lt")

    lines = headline.splitlines()
    if not 1 <= len(lines) <= 3 or any(not line.strip() for line in lines):
        raise ValueError("Use one to three non-empty headline lines.")
    size = 108
    while size >= 64:
        title_font = font(size, 780)
        if all(draw.textlength(line, font=title_font) <= 760 for line in lines):
            break
        size -= 2
    else:
        raise ValueError("Shorten the headline or split it across more lines.")

    for index, line in enumerate(lines):
        draw.text(
            (66, 240 + index * round(size * 1.04)), line,
            font=title_font, fill=PAPER, anchor="lt",
        )
    image.save(output, quality=92, optimize=True)


def site_card():
    image = Image.new("RGB", (1200, 630), INK)
    draw = ImageDraw.Draw(image)
    mark(image, 63, 60, 110, AMBER)
    draw.text((67, 240), "Anthony Humphreys", font=font(105, 740), fill=PAPER, anchor="lt")
    draw.line((72, 397, 1128, 397), width=2, fill="#514033")
    draw.text((72, 445), "Independent work", font=font(40, 650), fill=AMBER, anchor="lt")
    draw.text((606, 445), "Lancaster University", font=font(40, 650), fill=PAPER, anchor="lt")
    image.save(HERE / "site-social.jpg", quality=92, optimize=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--topic", help="Short series name")
    parser.add_argument("--title", help="Headline, with a | between lines")
    parser.add_argument("--background", type=Path, help="Optional photo or screenshot")
    parser.add_argument("--output", type=Path, default=Path("thumbnail.jpg"))
    args = parser.parse_args()
    if args.topic and args.title:
        thumbnail(args.topic, args.title.replace("|", "\n"), args.output, args.background)
    elif args.topic or args.title:
        parser.error("--topic and --title are required together")
    else:
        banner()
        avatar()
        watermark()
        site_card()
        thumbnail("AI WORKFLOWS", "How I use\nCodex", HERE / "thumbnail-codex.jpg")
        thumbnail("BUILD IN PUBLIC", "Building\nMezair Registry", HERE / "thumbnail-mezair-registry.jpg")
        thumbnail("ENGINEERING NOTES", "Who owns\nit in prod?", HERE / "thumbnail-ownership.jpg")

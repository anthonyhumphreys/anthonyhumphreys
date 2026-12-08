# Anthony Humphreys

**Independent AI and software development**

I share how I use AI in my own software projects, build developer tools in public, and make decisions that hold up once the code is running. My Lancaster University work has its own section on my site.

## YouTube profile

- **Name** · Anthony Humphreys
- **Handle** · [@anthonyhumphreysdev](https://www.youtube.com/@anthonyhumphreysdev)
- **Profile links** · [Personal site](https://anthonyhumphreys.dev) and [GitHub](https://github.com/anthonyhumphreys)

> I’m Anthony Humphreys. This is my personal channel for practical AI and software development. I share the tools I build independently, the coding-agent workflows I use, and the decisions that go into shipping software.
>
> Expect project walkthroughs, experiments, and lessons from building in public.
>
> Find the code and write-ups on my site.

## Visual identity

The AH monogram carries over from the site’s original icon. Use it in amber on graphite, with enough space around it to read as a circular avatar. Geist is the typeface for headings, captions, and body text.

- **Graphite** `#151210` for dark surfaces.
- **Parchment** `#F7EEE3` for text on dark surfaces and light page backgrounds.
- **Amber** `#FFAD61` for the mark and accents on dark surfaces. Use dark ink for text on amber.

The banner uses the AH mark and typography on a graphite background. The starter thumbnail artwork uses smoked glass and copper traces. It was made with the built-in ImageGen tool using the prompt preserved in [artwork-prompt.txt](artwork-prompt.txt).

## Ready-to-upload files

- [Banner](youtube-banner.jpg) · 2560 × 1440. The name, monogram, and strapline fit inside the central mobile crop.
- [Profile picture](youtube-avatar.png) · 800 × 800, with room for a circular crop.
- [Video watermark](youtube-watermark.png) · 160 × 160, transparent PNG.
- [Codex thumbnail](thumbnail-codex.jpg), [Mezair Registry thumbnail](thumbnail-mezair-registry.jpg), and [engineering thumbnail](thumbnail-ownership.jpg) · 1280 × 720 each.
- [Site share image](site-social.jpg) and [site icon](site-icon.png).

See [YouTube’s channel branding specifications](https://support.google.com/youtube/answer/10456525?hl=en-GB).

## First episodes

- **How I use Codex on real repos.** Walk through a real task from the initial brief to reviewing the diff and running checks. Start from [the Codex write-up](https://anthonyhumphreys.dev/blog/posts/how-i-use-codex).
- **Building Mezair Registry.** Explain why the registry exists, then walk through how it makes and records one package policy decision. Start from [the Mezair Registry write-up](https://anthonyhumphreys.dev/blog/posts/building-mezair-registry-with-codex).
- **Who owns it in prod?** Use a concrete handover to show who gets paged, what they need to know, and how the next team can safely make a change.

Lead each video with the task or decision, show the work on screen, and link to the repo or write-up in the description. The three thumbnail labels can double as playlist names once there are videos to group.

## Make a thumbnail

`render.py` uses Python 3 and Pillow. Run it from the repository root with one to three headline lines separated by pipes. Pass `--background path/to/image.jpg` to use an episode-specific photo or screenshot. Put its subject on the right so the text stays legible.

```sh
python3 brand/render.py --topic 'AI WORKFLOWS' --title 'How I use|Codex' --output ./thumbnail.jpg
```

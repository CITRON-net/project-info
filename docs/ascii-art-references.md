# ASCII art references

**Purpose.** This page collects the founder's style references for Klisson's ASCII and dot-matrix art: loading states (IDE-24), the terminal welcome banner (IDE-23) and any later decorative art. It links to the work of other people for inspiration only. None of these images is copied into a Klisson repository, and none may be traced, converted or shipped as Klisson art. Every Klisson piece is original. [ASCII art in loading states](interface.md#ascii-art-in-loading-states)

## Direction (2026-12-08)

Every Klisson ASCII piece can have colour, animation and small shader effects, such as shimmering or shining colours, glow, scanlines and dithering, in the range the generator below produces. These effects are optional. They follow the rules of IDE-23 and IDE-24: an easy off switch, a still frame with reduced motion, no flashing above three times a second, readable colours in both themes and on a projector, and text for assistive technology. They also stay within the minimum device's performance budget. Klisson's own renderer draws them from text and data, so the art does not depend on an outside service.

## Image references

Links only. The pictures stay on their owners' sites, and links to images hosted elsewhere can stop working at any time. Credit is given where the source is known.

| Reference | What to notice | Source and credit |
| --- | --- | --- |
| [Bokeh dither](https://devault.design/ascii-art-generator/library/bokeh-dither.webp) | Soft out-of-focus light rebuilt from one-bit dither | [Devault ASCII library](https://devault.design/ascii-art-generator/library/) |
| [City](https://devault.design/ascii-art-generator/library/city.webp) | A dense scene that stays readable as characters | [Devault ASCII library](https://devault.design/ascii-art-generator/library/) |
| [Rocket](https://devault.design/ascii-art-generator/library/rocket.webp) | A simple subject with strong outlines, suited to a loading animation | [Devault ASCII library](https://devault.design/ascii-art-generator/library/) |
| [Ukiyo-e waves, greyscale](https://ianparberry.com/art/ascii/shader/hires/ASCII-ukiyowaves2048-gray.png) | ASCII art computed by a pixel shader, with a small character ramp | Ian Parberry, [ASCII Art on a Pixel Shader](https://ianparberry.com/art/ascii/shader/) |
| [Dog](https://www.creativosonline.org/wp-content/uploads/2021/03/Arte-ASCII-perro.jpg) | Classic hand-made character art | Hosted by [Creativos Online](https://www.creativosonline.org/); artist not identified |
| [ASCII recipe thumbnail](https://assets.21st.dev/cdn-cgi/image/fit=scale-down,width=640,quality=75,format=webp/https://assets.21st.dev/ascii-recipes/thumbnails/user_3GPGUGW0kezwI1M261bFhugwynL/dcca5922-95d6-4455-b426-bf68f87a3b67.webp) | A web ASCII effect from a component gallery | Hosted by [21st.dev](https://21st.dev/); author not identified |
| [Animated piece](https://mir-s3-cdn-cf.behance.net/projects/404/6a8a19162774625.Y3JvcCwxMDgwLDg0NCwwLDExNw.gif) | Character art in motion | Hosted by [Behance](https://www.behance.net/); project page not identified |
| [Image](https://d25thuhsbcr6yb.cloudfront.net/m/s/51124/51114261/f-936721.png) | Dot-matrix or character style | Image file on a content delivery network; source page not identified |
| [Image](https://files.mastodon.social/media_attachments/files/113/329/890/169/320/995/original/e2c1d642869b7b75.jpeg) | Dot-matrix or character style | Attachment of a post on [mastodon.social](https://mastodon.social/); post not identified |
| [Thumbnail](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTNm1h7OopDL7Lq-ERQ-ZB3-t98eOP7IMKMP21YsYQnVPVl4U5yzMWgI54&s=10) | Dot-matrix or character style | Google image search thumbnail cache. The original page is unknown and this link may expire; replace it with the original when found. |

All ten image links answered on 2026-12-08. Where the source says "not identified", add the artist or page when it is found.

## Tool reference

[Devault ASCII art generator](https://devault.design/ascii-art-generator/app/) ([about the tool](https://devault.design/ascii-art-generator/)) turns a picture or a video into animated ASCII, braille, halftone, dither or brick art in the browser, with colour, glow and shimmer effects. It is a useful way to explore styles and settings before designing Klisson's own art.

**Can its output be used in Klisson?** Its [terms](https://devault.design/ascii-art-generator/terms/) (dated 2 December 2026, read on 2026-12-08) say what you make is yours, and you are responsible for having the right to use the pictures you put in. Library pieces may be downloaded for personal or commercial projects, credit appreciated, but not resold as a collection. Plain-language reading, not legal advice:

- **Usable:** art made in the generator from a picture Klisson owns, such as our own emblem or an original drawing, can be released under Klisson's own licences like any other original asset: CC BY-SA 4.0 in course material, and the platform licence in the app until the founder picks a licence for interface art. Record the source picture and the tool settings with the piece.
- **Not shipped:** pieces from the Devault library, and anything made from someone else's picture. The terms allow use in projects but do not clearly let us relicense them to everyone under CC BY-SA, so they stay references only.
- **Not a dependency:** the tool is a free proprietary service that needs an account to export and may change. Klisson's renderer and art files must work without it.

[Interface design](interface.md) · [Licences and permissions](source-and-permissions.md) · [Implementation checklist](../TODO.md)

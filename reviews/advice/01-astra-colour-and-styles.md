# Astra on colour and neighbouring styles

Advice, not a review: asked of `gpt-6.3-astra` on 31 December 2026 with nine pictures from candidate 11. Nothing below has been edited.
Its historical claims and links are as given; what we checked is in [styles.md](../../docs/styles.md).

## The question

You are an art director with deep knowledge of animation and graphic-arts history. You are advising, not reviewing. Do not change any files.

RubberHose (the current directory) is a PostScript library that draws and animates in the manner of cartoons of about 1928-1931. Everything so far is black, white and grey; the only colour is a whole-frame print tint (lib/stock.ps: sepia, blue night, an approximate two-colour). The attached pictures show where it stands. Characters: Inkwell (a bottle of ink who paints, beret, striped bow), Lucky (a poor, kind die who runs a street game and always loses), Professor Hoot (owl), an alphabet with limbs, and Felix (1928) and Bimbo (1930) drawn from public domain films.
What the medium does well: tapered brush contours, flat cel fills, boneless limbs, layered painted backgrounds (wash, dry brush, gouache-like body colour, grain), lettering, key-pose animation at 24 fps, short films with our own synthesised music. Rendering is vector PostScript with transparency; no photographs, no 3D renderer.

The owner asks two things: "What about colour pieces?" and "other similar styles to work on".

Please answer:
A. COLOUR. How should true colour come to this work so it is period-true and beautiful, rather than grey art filled in with modern bright colour? For (1) two-colour work of about 1930-34 (Cinecolor, two-strip Technicolor: what could and could not be made, with approximate sRGB values for inks, skin/cream, background masses), (2) early three-colour work of about 1934-37, (3) anything else worth it, such as hand-tinted or stencil colour, lobby cards and posters in 3-4 flat lithograph inks. Say how ink line, character flats and background should differ in value and saturation, and the mistakes you would reject.
B. STYLES. Name 6-8 neighbouring styles worth a module or a piece, ranked. For each: period and place; the five or so visible rules which make it recognisable; why it suits (or strains) this medium; one concrete piece to make with OUR characters; and rights or taste cautions. Look beyond the obvious American studios (for instance silhouette film, 1920s advertising and poster art, newspaper comic pages, mid-century flat design, early Japanese or European animation), and do not pick a style only because it is famous. Living or recent artists' personal styles are out.
C. THE FIRST THREE. Choose the three pieces you would make first, at least two in colour, each with a composition (what is where, light, focal point, value plan), a named palette with hex values and proportions, and what would make you reject the result.
D. WHAT TO LEAVE ALONE in the present look.

Be concrete and opinionated. Mark historical facts you are unsure of. Do not claim to have looked anything up if you have not. About 1200-1800 words.

## The answer

# RubberHose in colour, and where to go next

My instinct is to make **two-colour RubberHose a house speciality**. It occupies a particularly lovely historical interval, and the restrictions of the process favour exactly the sort of drawing you have developed. A black ink bottle, a white die and an owl in evening dress could have been invented to demonstrate it.

I would also establish a small graphic-arts department alongside the cartoon department. Some of the most interesting things you could make with this library would be things a cartoon studio might have commissioned from a printer across town.

## A. Colour

### 1. Two-colour, circa 1930–34

Two related processes deserve slightly different treatments.

Technicolor's Process III used red and green photographic records and transferred orange-red and blue-green dyes onto the print. Cinecolor, introduced in 1932, carried its two colour images on opposite sides of the film. *King of Jazz* (1930) and *Poor Cinderella* (1934) are useful respective reference points. [Technicolor III](https://filmcolors.org/timeline-entry/1300/) · [Cinecolor](https://filmcolors.org/timeline-entry/1297/)

Both could produce remarkably handsome complexions, rusts, reds, browns, cold sea colours and near-neutrals. Technicolor had particular difficulty with accurate blues, yellows and purples. Cinecolor could give a more persuasive blue, with serious compromises elsewhere, particularly in greens and purples. A lemon, a violet and a green apple would make a dreadful demonstration of either system. [George Eastman Museum](https://www.eastman.org/technicolor/technology/two-color-process) · [Cinecolor process](https://www.widescreenmuseum.com/oldcolor/cinecolor2.htm)

These are my proposed **sRGB art-direction palettes**. They are approximations by eye, with no claim to measured dye reproduction.

| Use | Technicolor-inspired, 1930 | Cinecolor-inspired, 1934 |
|---|---|---|
| Dense drawing ink | `#191B19` | `#171D21` |
| Eye and glove white | `#FFF4DE` | `#FBF3E6` |
| Cream, paper, ivory | `#EBD5B0` | `#E9DCC5` |
| Warm complexion | `#E7A17D` | `#E2AA88` |
| Strong warm accent | `#CE5940` | `#D55836` |
| Strong cool accent | `#258B88` | `#367991` |
| Background shadow | `#406766` | `#365C64` |
| Background middle | `#A89780` | `#789497` |
| Background light | `#CDBDA1` | `#BACBC5` |

The important discovery is that `#CE5940` and `#258B88` have almost identical perceptual lightness. You could paint two equally dark objects in those colours and obtain a wonderful chromatic argument between them. The present `/twocolour` mapping necessarily gives two identical greys the same colour.

**Give objects their own colours.** The existing `rh.tone` already accepts RGB. I would extend that principle to scenery and establish named paints for each production, retaining the stock treatments separately.

For *Wet Paint*, give Inkwell a petrol-green beret, vermilion bow stripes, warm ivory label and near-black bottle. Give his painted counterpart a magnificent rusty moustache. Let the window be cold, the plaster warm and the floor a mixture of the two. Keep the moon almost colourless.

My working rules would be:

- **Ink** occupies the bottom 5–12% of the perceptual lightness scale. Allow a little coloured black. Preserve strong silhouettes.
- **Cels** have decisive, opaque local colour. Give each character one substantial colour and one small answering accent.
- **Scenery** generally lives between 35% and 75% lightness, with less chroma than the principal cel colours. Paint the variation into the washes.
- **Whites** belong particularly to eyes, gloves and revelations. A whitewashed wall should rarely be as bright as a glove.
- **Print effects** come last. Slight softness and occasional imperfect registration are plenty.

I would reject electric turquoise, indiscriminate orange shadows, conspicuous RGB fringes, coloured highlights on every limb and the familiar contemporary orange-and-teal cinema grade.

### 2. Three-colour, circa 1934–37

Three-colour Technicolor had already reached cartoons with *Flowers and Trees* in 1932. Its cyan, magenta and yellow dye transfers made a much larger colour vocabulary possible. By 1935, colour planning was being explicitly discussed as part of dramatic construction. Natalie Kalmus's contemporary [*Color Consciousness*](https://www.eastman.org/sites/default/files/technicolor/pdfs/ColorConsultants_ColorConsciousness.pdf) is excellent reading on this subject. [Eastman Museum on dye transfer](https://www.eastman.org/technicolor/technology/dye-transfer-printing)

I would introduce **proper blues, butter yellows, apple greens and occasional lavender**. These should feel like discoveries.

| Paint | Hex | Paint | Hex |
|---|---|---|---|
| Blue-black | `#202126` | Vermilion | `#C34C35` |
| Porcelain | `#FFF5DE` | Butter yellow | `#F6D96C` |
| Cornflower | `#527BBC` | Ultramarine | `#3256AC` |
| Leaf green | `#679452` | Lavender grey | `#948694` |
| Rose plaster | `#C48374` | Dusty sage | `#92AA9F` |

Try dark aubergine internal lines on warm objects, dark green internal lines on foliage, and retain nearly black outer contours on the principals. Introduce a second flat shadow shape where the lighting warrants it. Keep the backgrounds painterly and the cels deliciously simple.

Early colour can be very **fresh**. I would reject a universal brown patina almost as quickly as neon colour. A beautifully preserved new print is a better aspiration than an elderly television transfer.

### 3. Applied colour and printed colour

**Stencil colour** deserves a miniature film of its own. Earlier French Pathé practice used a separate stencil for each colour, applying translucent dyes selectively to monochrome film. The results could be astonishingly precise. [BFI on applied colour](https://www.bfi.org.uk/lists/10-best-film-colour-systems)

Let Inkwell paint a black-and-white street into colour, one object at a time. A pink parasol, green leaves, a yellow lamp. Leave the underlying modelling and much of the world untouched.

**Lithographic colour** deserves a permanent module. Start with cream paper `#F2DFB8`, black `#211E1B`, vermilion `#D4462E`, Prussian blue `#224967` and optional yellow `#E7AC35`. Build separate printing shapes, deliberate overlaps and paper knockouts. Obtain additional hues through overprinting. This follows the logic of successive printing matrices in [colour lithography](https://www.metmuseum.org/perspectives/materials-and-techniques-printmaking-lithograph).

Make lobby cards, theatre bills, programmes and advertisements for fictitious products. Leave the film gate and scratches off the paper.

## B. Seven neighbouring styles, ranked

These are ranked by what I think they would yield for *this* library.

### 1. Silhouette fairy-tale film — Germany, 1920s

Black articulated figures, eloquent profiles, pierced detail, translucent planes of scenery and changes of atmospheric colour. The great technical challenge is making a gesture legible entirely around its perimeter. PostScript's paths and clipping are ideal. [Historical reference](https://www.bfi.org.uk/lists/10-great-animated-films-directed-by-women)

**Piece — *Two O's*.** Hoot manufactures the missing letters of his name by hooting them into the night.

Develop original silhouettes and architecture. Leave the period's exoticised fantasy imagery behind.

### 2. Sachplakat, the object poster — Germany, 1905–25

One enormous object, an uninterrupted ground, two or three flat inks, a short hand-lettered name and ruthless elimination of incidental detail. Your characters are already products with personalities. [Poster House on the form](https://posterhouse.org/blog/julius-klinger-a-little-blog-of-terms/)

**Piece — *SPILLPROOF*.** Inkwell upside down above a very small, very incriminating drop.

Use invented brands. Resist adding a decorative border, a second joke or a paragraph of sales copy.

### 3. The Sunday colour comic page — United States, 1900–30

A broad ornamental masthead, emphatic black key drawing, rhythmic panel sizes, economical screened colours and a final panel that changes the meaning of the page. Animation poses become exceptionally useful assets here. [Historical printing practice](https://thenib.com/color-archive/)

**Piece — *Lucky's Longest Throw*.** A die rolls through every panel, down a staircase formed by the gutters, and into somebody else's piggy bank.

Avoid inherited racial caricatures and period dialect comedy. Make the page architecture carry the humour.

### 4. Chiyogami cut-paper animation — Japan, late 1920s–early 1930s

Patterned decorative paper, overlapping cut edges, pivoted limbs, simplified profile action and rhythmic replacement of shapes. The Japanese National Film Archive documents this remarkable [early cutout tradition](https://animation.filmarchives.jp/en/writer03.html).

**Piece — *The Professor's Library*.** Hoot's patterned books unfold into birds and migrate.

Keep the pattern attached to each moving paper part. Invent your own repeat designs and avoid turning the piece into a collection of cultural souvenirs. The colour of the papers and the colour obtainable in contemporary release prints are separate questions.

### 5. Pochoir fashion illustration — Paris, 1912–25

Fine economical contours, hand-stencilled colour, elongated poses, lavish textile patterns and large areas of untouched paper. The [*Gazette du bon ton*](https://www.metmuseum.org/art/collection/search/591869) is the place to begin.

**Piece — *The Autumn Collection*.** Six plates of Inkwell modelling six increasingly impossible bows and berets.

Your brush and pattern facilities suit it beautifully. The strain is achieving elegance with a short, broad bottle. Take the absurdity completely seriously.

### 6. Direct-film advertising abstraction — Britain, 1930s

Painted streaks, irregular dots, repeating graphic cells, rhythmic changes of direction and sudden readable lettering. The GPO commissioned experiments including [*A Colour Box* (1935)](https://player.bfi.org.uk/free/film/watch-a-colour-box-1935-online).

**Piece — *Special Delivery*.** The letters of POST disintegrate into coloured percussion and reassemble inside an envelope.

Use your own score and invent the correspondences between sound and shape. Avoid mechanically pulsing every object on every beat.

### 7. Zagreb-school graphic comedy — Yugoslavia, late 1950s–60s

Geometric caricature, shallow space, sparse sets, sharply selective movement and visual satire developed through impossible transformations. Its deliberate reduction of movement is well documented in the [UNESCO nomination](https://media.unesco.org/sites/default/files/webform/mow001/unesco-international-memory-of-the-world-register.pdf).

**Piece — *The Department of Chance*.** Lucky must obtain six official stamps before he may roll a one.

This requires the greatest departure from your present acting. Hold whole bodies still for seconds. Animate an eyebrow or a bureaucratic stamp. Avoid the generic boomerangs-and-starbursts version of mid-century design.

## C. The first three pieces

Percentages below are approximate shares of the visible picture, including variations within each colour family.

### 1. *One Red Cent* — a two-colour short

Lucky's last penny rolls towards a street musician's empty hat. He catches it with his cane, notices the patch on the hat, reverses the cane and gently putts it in.

Compose low across the pavement. Lucky occupies the left third, the musician's worn shoe and instrument enter from the right, and the penny crosses the illuminated middle. A shop window supplies warm light against a cold street. Hold on Lucky's decision.

**Palette — Copper and Rain**

| Colour | Hex | Area |
|---|---|---:|
| Rainwashed blue-green | `#527574` | 38% |
| Warm stone | `#A88D79` | 25% |
| Pale window light | `#A3BFB8` | 15% |
| Ink | `#172023` | 12% |
| Ivory | `#F6EBD6` | 8% |
| New copper | `#D55836` | 2% |

**Reject** if the penny disappears at thumbnail size, anything else is equally red, or Lucky's kindness needs an explanatory title card.

### 2. *A Borrowed Blue* — a three-colour short

Inkwell takes the blue out of the sky through his garret window and paints a sea on his canvas. A little white cloud follows the colour across the room and becomes a sail.

Window upper left, easel right, bottle low between them. The brush draws the great connecting diagonal. Begin with a warm, slightly dingy interior. Transfer the largest saturated mass across the composition during the action. The lightest thing in the final picture is the little sail.

**Palette — A Fine Day Indoors**

| Colour | Hex | Area |
|---|---|---:|
| Sage plaster | `#92AA9F` | 30% |
| Apricot light | `#D69B83` | 22% |
| Summer blue | `#527BBC` | 18% |
| Blue-black | `#202126` | 13% |
| Canvas cream | `#FFF5DE` | 12% |
| Butter yellow | `#F6D96C` | 5% |

**Reject** if the blue appears anywhere prematurely, the paint becomes a glowing digital effect, or the eye follows the furniture instead of the brush.

### 3. *Two O's* — a silhouette miniature

A rooftop sign reads **H  T**. Hoot, perched on the left chimney, sounds two calls. Two hollow letters float into the gap. He hiccups. A third O squeezes in, and the T reluctantly steps sideways.

Give the sky two-thirds of the frame. A rising moon supplies the backlight. Keep the beak, extended wing and departing letters clear of every roofline. Use three receding layers of chimneys and aerials.

**Palette — Blackberry Moon**

| Colour | Hex | Area |
|---|---|---:|
| Dusk violet | `#625472` | 40% |
| Lilac haze | `#AD99AD` | 23% |
| Cut-paper black | `#17141C` | 22% |
| Moonlit cream | `#F5DFB0` | 15% |

**Reject** if Hoot needs white eyeballs to act, the letters resemble computer typography, or anything moves continuously merely to keep the scene alive.

## D. What to leave alone

- **The black-and-white films.** Keep them as finished works in their own right. Make colour a new production decision.
- **Inkwell's great black mass.** It is an exceptionally useful design. Colour his accessories and surroundings.
- **Lucky's proportions and humanity.** The boater, cane, shoes and precarious dignity are worth more than elaborate surface decoration.
- **Hoot's revolving head and feather-hands.** They are the beginnings of a whole vocabulary of character-specific movement.
- **The distinction between inked actors and painted scenery.** Preserve it through every change of palette.
- **Ballyhoo and Bijou.** The lettering is strong enough to have an independent life in print.
- **The historical specificity of Felix and Bimbo.** Keep those studies separate from the colour experiments and commercial-looking posters. Let the original cast own the new territory.

Above all, preserve the pleasure of a brush making a shape. That is the continuity I would want across a monochrome cartoon, a brilliant colour short, a paper silhouette and a four-ink advertisement.

**Make *One Red Cent* first.** It would establish a colour language, give Lucky a genuinely affecting performance, and demonstrate something unusually valuable about this medium. Two colours can tell a story.
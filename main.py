"""One Perfect Dish: Beef Rendang, the slow-cooked crown of Padang cooking.

Prints one concrete Indonesian recipe: the dish, its ingredients with
amounts, and clear steps a home cook can follow. The recipe is kept as
named sections so each part (intro, ingredients, spice paste, method,
notes) can be edited on its own without touching the others.
"""

import os

TITLE = "BEEF RENDANG (Rendang Sapi) - serves 6, about 3 hours, mostly unattended"

INTRO = """The dish: beef simmered in spiced coconut milk until the sauce reduces to a
dark, glossy, almost-dry coating that clings to every cube. It is patient
food - the magic happens in the last 30 minutes, when the coconut oil
separates and fries the spices right onto the meat. Serve with steamed
jasmine rice and something pickled and sharp alongside."""

INGREDIENTS = """INGREDIENTS
- 1 kg beef chuck or shin, cut into 4 cm cubes
- 800 ml full-fat coconut milk (2 cans), well shaken
- 3 tbsp neutral oil
- 2 stalks lemongrass, white part only, bruised and tied in a knot
- 4 kaffir lime leaves, torn
- 2 Indonesian bay leaves (daun salam), or regular bay
- 1 turmeric leaf if you can find it (optional)
- 1 cinnamon stick, 3 star anise, 4 cloves, 3 green cardamom pods
- 1.5 tsp fine salt, plus more to taste
- 1 tbsp palm sugar (gula merah), grated, or dark brown sugar
- 1 tbsp tamarind paste loosened in 3 tbsp warm water"""

SPICE_PASTE = """SPICE PASTE (bumbu) - blend smooth with a splash of water
- 8 shallots, peeled
- 6 garlic cloves
- 6 large red chillies, deseeded for medium heat
- 5-10 bird's eye chillies, to your courage
- 40 g fresh ginger, peeled
- 40 g galangal, peeled (or extra ginger)
- 30 g fresh turmeric, peeled, or 2 tsp ground turmeric
- 4 candlenuts, or 6 macadamia nuts
- 1 tsp ground coriander, 1/2 tsp ground cumin, 1/2 tsp white pepper"""

METHOD = """METHOD
1. Blend all spice-paste ingredients to a smooth, brick-red paste.
2. Heat the oil in a heavy pot over medium heat. Fry the paste with the
   lemongrass, lime leaves, bay, cinnamon, star anise, cloves and cardamom
   for 8-10 minutes, stirring, until it darkens, smells sweet rather than
   raw, and oil beads at the edges.
3. Add the beef and toss for 3-4 minutes so every cube is coated and just
   sealed on the outside.
4. Pour in the coconut milk, salt, palm sugar and tamarind water. Bring to
   the gentlest simmer - lazy bubbles, never a rolling boil, or the coconut
   milk splits too early.
5. Simmer uncovered on low for 2 to 2.5 hours, stirring every 15 minutes
   and scraping the bottom. The sauce will go from soupy, to creamy, to
   thick and caramel-brown. Top up with a splash of water only if it
   catches before the beef is tender.
6. When the beef yields to a spoon and the sauce is a dark, oily paste
   clinging to the meat (you should hear a soft fry, not a simmer), cook
   10-15 minutes more, stirring often, until it is mahogany-dark and
   glossy. This final frying in its own coconut oil is rendang.
7. Rest 15 minutes. Taste: it should be rich, warm-spiced, gently sweet,
   with heat arriving late. Add salt a pinch at a time.
8. Serve over steamed jasmine rice with cucumber and pickled shallots.
   Leftovers keep 5 days in the fridge and taste better on day two -
   rendang was invented to travel."""

NOTES = """Cook's notes: do not rush step 5 with high heat; tenderness and colour
both come from time. If your coconut milk is thin, add 100 g creamed
coconut in step 4. For chicken rendang (kalio style), simmer only
45 minutes and stop while the sauce is still pourable."""

SECTIONS = [TITLE, INTRO, INGREDIENTS, SPICE_PASTE, METHOD, NOTES]

RECIPE = "\n\n".join(SECTIONS) + "\n"


def get_recipe() -> str:
    """Return the full recipe text exactly as printed."""
    return RECIPE


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_recipe())
    except OSError:
        pass
    print(get_recipe())


if __name__ == "__main__":
    main()

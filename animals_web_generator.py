"""Generate an HTML animal catalogue from the supplied JSON data."""

import json
from html import escape


def load_data(file_path):
    """Load and return the animal data from a JSON file."""
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def serialize_animal(animal_obj):
    """Create the HTML card for a single animal."""
    characteristics = animal_obj.get("characteristics") or {}
    locations = animal_obj.get("locations") or []
    name = animal_obj.get("name") or "Unknown animal"
    fields = [
        ("Diet", characteristics.get("diet")),
        ("Location", locations[0] if locations else None),
        ("Type", characteristics.get("type")),
        ("Skin type", characteristics.get("skin_type")),
        ("Lifespan", characteristics.get("lifespan")),
        ("Habitat", characteristics.get("habitat")),
    ]
    output = '<li class="cards__item">\n'
    output += f'  <div class="card__title">{escape(str(name))}</div>\n'
    output += '  <div class="card__text"><ul class="animal-details">\n'
    for label, value in fields:
        if value:
            output += (f'    <li class="animal-details__item">'
                       f'<strong>{label}:</strong> {escape(str(value))}</li>\n')
    output += '  </ul></div>\n</li>\n'
    return output


def choose_skin_type(animals):
    """Show the available skin types and return the user's choice."""
    skin_types = set()
    for animal in animals:
        skin_type = (animal.get("characteristics") or {}).get("skin_type")
        if skin_type:
            skin_types.add(skin_type)
    skin_types = sorted(skin_types)
    print("Available skin types: " + ", ".join(skin_types))
    print("Press Enter to display all animals, including missing skin types.")
    while True:
        choice = input("Enter a skin type: ").strip()
        if not choice:
            return None
        for skin_type in skin_types:
            if choice.casefold() == skin_type.casefold():
                return skin_type
        print("Please enter a skin type from the list, or press Enter for all.")


def main():
    """Read the data and template, then generate the animal catalogue."""
    animals = load_data("animals_data.json")
    skin_type = choose_skin_type(animals)
    output = ""
    for animal in animals:
        animal_skin = (animal.get("characteristics") or {}).get("skin_type")
        if skin_type is None or animal_skin == skin_type:
            output += serialize_animal(animal)
    with open("animals_template.html", "r", encoding="utf-8") as handle:
        template = handle.read()
    html = template.replace("__REPLACE_ANIMALS_INFO__", output)
    with open("animals.html", "w", encoding="utf-8") as handle:
        handle.write(html)
    print("Website was successfully generated to animals.html.")


if __name__ == "__main__":
    main()

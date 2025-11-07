chemical_elements_list = [
        "hydrogen", "helium", "lithium", "beryllium", "boron", "carbon", "nitrogen", "oxygen", "fluorine", "neon",
        "sodium", "magnesium", "aluminum", "silicon", "phosphorus", "sulfur", "chlorine", "argon", "potassium",
        "calcium",
        "scandium", "titanium", "vanadium", "chromium", "manganese", "iron", "cobalt", "nickel", "copper", "zinc",
        "gallium", "germanium", "arsenic", "selenium", "bromine", "krypton", "rubidium", "strontium", "yttrium",
        "zirconium",
        "niobium", "molybdenum", "technetium", "ruthenium", "rhodium", "palladium", "silver", "cadmium", "indium",
        "tin",
        "antimony", "iodine", "tellurium", "xenon", "cesium", "barium", "lanthanum", "cerium", "praseodymium",
        "neodymium",
        "promethium", "samarium", "europium", "gadolinium", "terbium", "dysprosium", "holmium", "erbium", "thulium",
        "ytterbium",
        "lutetium", "hafnium", "tantalum", "tungsten", "rhenium", "osmium", "iridium", "platinum", "gold", "mercury",
        "thallium", "lead", "bismuth", "polonium", "astatine", "radon", "francium", "radium", "actinium", "thorium",
        "protactinium", "uranium", "neptunium", "plutonium", "americium", "curium", "berkelium", "californium",
        "einsteinium", "fermium",
        "mendelevium", "nobelium", "lawrencium", "rutherfordium", "dubnium", "seaborgium", "bohrium", "hassium",
        "meitnerium", "darmstadtium",
        "roentgenium", "copernicium", "nihonium", "flerovium", "moscovium", "livermorium", "tennessine", "oganesson"
    ]
def element_sequences(element,chemical_elements,sequence=[]):
    last_letter = element[-1]
    possible_elements = []
    if not sequence:
       sequence.append(element)
    for i in chemical_elements:
        if i[0] == last_letter and i not in sequence:
            possible_elements.append(i)
    if not possible_elements:
        return sequence
    longest = sequence
    for j in possible_elements:
        new_sequence = sequence+[j]
        result = element_sequences(j,chemical_elements,new_sequence)
        if len(result)> len(longest):
            longest = result
    return longest
    
print(element_sequences('lead',chemical_elements_list))
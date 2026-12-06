"""Authoring components for bilingual, statically typeset lesson mathematics."""
from html import escape

# Use the course localizer for prose. TeX delimiters travel with the sentence,
# so translators can reorder words and symbols without splitting the sentence.
translations = {}


def words(en, zh):
    translations[" ".join(en.split())] = zh
    return escape(en, quote=False)


def inline(tex):
    return '<span translate="no">' + r"\(" + tex + r"\)" + "</span>"


def display(*rows):
    return '<div class="math-lines" translate="no">' + "".join(r"\[" + row + r"\]" for row in rows) + "</div>"


def equation(title, content, meaning):
    return f'<div class="math-card"><h3>{title}</h3>{content}<p>{meaning}</p></div>'


def symbol(tex, name, definition):
    return (f'<details class="math-symbol"><summary>{inline(tex)} <span>{name}</span></summary>'
            f'<p>{definition}</p></details>')


def derivation(identifier, steps):
    previous = words("Previous step", "上一步")
    following = words("Next step", "下一步")
    panels = "".join(f'<li><h4>{title}</h4>{formula}<p>{explanation}</p></li>'
                     for title, formula, explanation in steps)
    return (f'<div class="math-derivation math-card" id="{identifier}"><ol>{panels}</ol>'
            f'<div class="math-navigation" hidden><button type="button" data-back>{previous}</button>'
            f'<output aria-live="polite"></output><button type="button" data-next>{following}</button></div></div>')


def disclosure(title, body):
    return f'<details class="math-proof"><summary>{title}</summary>{body}</details>'


def annotated(key, lhs, terms, *, end="", active=0):
    """Each brace, caption and explanation describe the same algebraic factor."""
    pieces = [f'<span class="eq-lhs">{inline(lhs)}</span>']
    notes = []
    for i, (operator, tex, label, meaning, control) in enumerate(terms):
        note_id = f"{key}-note-{i}"
        link = f' data-eq-control="{control}"' if control else ""
        slot = f'<!--eq-input:{control}-->' if control else ""
        # The anchor also works on a static page, where every note is visible.
        brace = inline(r"\displaystyle\underbrace{" + tex + "}")
        pieces.append(f'<span class="eq-piece">{inline(operator) if operator else ""}'
                      f'<span class="eq-factor"><a href="#{note_id}" class="eq-term"{link} aria-controls="{note_id}">'
                      f'{brace}<span class="eq-caption">{label}</span></a>{slot}</span></span>')
        notes.append(f'<p id="{note_id}" class="eq-note"><strong>{label}</strong> {meaning}</p>')
    if end:
        pieces.append(inline(end))
    return (f'<div id="{key}" class="annotated-equation" data-initial-term="{active}">'
            f'<div class="eq-expression">{"".join(pieces)}</div>'
            f'<div class="eq-notes">{"".join(notes)}</div></div>')


def part(tex, en, zh, why_en, why_zh, *, op="", control=None):
    return op, tex, words(en, zh), words(why_en, why_zh), control

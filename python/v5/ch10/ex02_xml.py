"""The same requirement in the standard's own form."""

import textwrap

import specs

doc = specs.build()
text = doc.to_string()
start = text.index('<specification name="Fire doors')
end = text.index("</specification>", start) + len("</specification>")
print(textwrap.dedent(" " * 8 + text[start:end]))
print(
    len(doc.specifications),
    "specifications,",
    len(text.splitlines()),
    "lines of XML in all",
)

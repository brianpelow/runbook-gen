"""Confluence storage format is XHTML, so text must be escaped."""

from runbookgen.core.exporter import _markdown_to_confluence


def test_markup_in_text_and_code_is_escaped() -> None:
    out = _markdown_to_confluence("# A & B\n\n```sh\ncurl <host> && echo **x**\n```\n")
    assert "<h1>A &amp; B</h1>" in out
    assert "<pre>curl &lt;host&gt; &amp;&amp; echo **x**\n</pre>" in out

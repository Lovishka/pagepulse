from bs4 import BeautifulSoup
from utils import (
    get_title,
    get_meta_description,
    get_h1_count,
    get_images_missing_alt,
    get_word_count,
)

sample_html = """
<html>
<head>
    <title>Page Pulse</title>
    <meta name="description" content="Website audit tool">
</head>
<body>

<h1>Welcome</h1>

<p>Hello world from Page Pulse.</p>

<img src="a.jpg">
<img src="b.jpg" alt="Sample Image">

</body>
</html>
"""

def test_happy_path():
    soup = BeautifulSoup(sample_html, "html.parser")

    assert get_title(soup) == "Page Pulse"
    assert get_meta_description(soup) == "Website audit tool"
    assert get_h1_count(soup) == 1
    assert get_images_missing_alt(soup) == 1
    assert get_word_count(soup) > 0

def test_missing_title():
    html = """
    <html>
        <body>
            <h1>Hello</h1>
        </body>
    </html>
    """

    soup = BeautifulSoup(html, "html.parser")

    assert get_title(soup) is None

def test_missing_meta_description():
    html = """
    <html>
        <head>
            <title>Sample Page</title>
        </head>
        <body>
            <h1>Hello</h1>
        </body>
    </html>
    """

    soup = BeautifulSoup(html, "html.parser")

    assert get_meta_description(soup) is None

def test_multiple_h1():
    html = """
    <html>
        <body>
            <h1>One</h1>
            <h1>Two</h1>
        </body>
    </html>
    """

    soup = BeautifulSoup(html, "html.parser")

    assert get_h1_count(soup) == 2

def test_images_missing_alt():
    html = """
    <html>
        <body>
            <img src="a.jpg">
            <img src="b.jpg" alt="Image">
            <img src="c.jpg">
        </body>
    </html>
    """

    soup = BeautifulSoup(html, "html.parser")

    assert get_images_missing_alt(soup) == 2
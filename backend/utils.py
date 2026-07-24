from bs4 import BeautifulSoup


def get_title(soup: BeautifulSoup):
    if soup.title and soup.title.string:
        return soup.title.string.strip()
    return None


def get_meta_description(soup: BeautifulSoup):
    meta = soup.find("meta", attrs={"name": "description"})

    if meta and meta.get("content"):
        return meta.get("content").strip()

    return None


def get_h1_count(soup: BeautifulSoup):
    return len(soup.find_all("h1"))


def get_images_missing_alt(soup: BeautifulSoup):

    images = soup.find_all("img")

    count = 0

    for img in images:

        if not img.get("alt") or img.get("alt").strip() == "":
            count += 1

    return count


def get_word_count(soup: BeautifulSoup):

    text = soup.get_text(separator=" ", strip=True)

    return len(text.split())
"""Dependency-free checks that the Arizona room prices and checkout links stay in step."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECKOUT = 'https://coachingwithdralicia.teachable.com/purchase?product_id='
ROOMS = {
    'Single Room': (CHECKOUT + '6871992', '$5,500'),
    'Double Room': (CHECKOUT + '6958895', '$4,500'),
}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.hrefs.append(dict(attrs).get('href', ''))


def section(html, marker, end='</section>'):
    start = html.index(marker)
    return html[start:html.index(end, start)]


class ArizonaBookingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = (ROOT / 'arizona-retreat.html').read_text()
        cls.home = (ROOT / 'index.html').read_text()
        cls.reserve = section(cls.page, '<section class="section arizona-reserve-section" id="reserve"')

    def test_each_room_card_pairs_its_price_with_its_link(self):
        cards = re.findall(r'<article class="room-option".*?</article>', self.reserve, re.S)
        self.assertEqual(len(cards), 2)
        for card, (name, (url, price)) in zip(cards, ROOMS.items()):
            self.assertIn(f'>{name}</h3>', card)
            self.assertIn(f'>{price} <span>per person</span>', card)
            parser = Links()
            parser.feed(card)
            self.assertEqual(parser.hrefs, [url])
            self.assertEqual(self.page.count(url), 1)

    def test_checkout_links_are_https_teachable_and_open_safely(self):
        for url, _ in ROOMS.values():
            tag = re.search(r'<a [^>]*href="' + re.escape(url) + '"[^>]*>', self.page).group(0)
            self.assertIn('target="_blank"', tag)
            self.assertIn('rel="noopener noreferrer"', tag)

    def test_reserve_section_comes_first_and_ctas_point_to_it(self):
        self.assertLess(self.page.index('id="reserve"'), self.page.index('id="priority-list"'))
        self.assertIn('<a class="announcement-link" href="#reserve">', self.page)
        self.assertIn('<a class="btn" href="#reserve">Reserve Your Room</a>', self.page)
        self.assertIn('href="/arizona-retreat.html#reserve">Reserve Your Room</a>', self.home)

    def test_prices_match_everywhere_they_appear(self):
        faq = section(self.page, '<section class="section" id="questions"')
        self.assertIn('A single room is $5,500. A double room is $4,500 per person.', faq)
        self.assertIn('Single room $5,500 · Double room $4,500 per person', self.home)
        for html in (self.page, self.home):
            self.assertNotIn('$5,795', html)

    def test_no_stale_pre_registration_copy(self):
        for phrase in ('registration opens', 'Opening soon', 'before it opens to the public',
                       'January launch', 'booking-link', 'checkoutUrl', 'Now forming'):
            self.assertNotIn(phrase, self.page)
            self.assertNotIn(phrase, self.home)

    def test_inline_config_matches_module_config(self):
        inline = re.search(r'const config = Object\.freeze\(\{(.*?)\}\);', self.page, re.S).group(1)
        module = (ROOT / 'src/retreat-config.js').read_text()
        module = re.search(r'Object\.freeze\(\{(.*?)\}\);', module, re.S).group(1)
        self.assertEqual(inline.strip(), module.strip())


if __name__ == '__main__':
    unittest.main()

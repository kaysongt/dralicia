"""Dependency-free checks for the Arizona retreat page: prices, checkout links, and page structure."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECKOUT = 'https://coachingwithdralicia.teachable.com/purchase?product_id='
ROOMS = {
    'single': ('Single Room', CHECKOUT + '6871992', '$5,500', '5500'),
    'double': ('Double Room', CHECKOUT + '6958895', '$4,500', '4500'),
}


def section(html, marker, end='</section>'):
    start = html.index(marker)
    return html[start:html.index(end, start)]


class ArizonaBookingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = (ROOT / 'arizona-retreat.html').read_text()
        cls.home = (ROOT / 'index.html').read_text()
        cls.reserve = section(cls.page, '<section class="section az-reserve" id="reserve"')

    def test_each_price_row_pairs_with_its_checkout_link(self):
        for key, (name, url, price, amount) in ROOMS.items():
            row = re.search(rf'<div class="az-price-row" id="room-{key}">(.*?)</div>\s*(?=<div class="az-price-row"|</div>)', self.reserve, re.S)
            self.assertIsNotNone(row, key)
            self.assertIn(f'<strong>{name}</strong>', row.group(1))
            self.assertIn(f'<span class="az-price">{price}</span>', row.group(1))
            link = re.search(r'<a [^>]*href="' + re.escape(url) + '"[^>]*>([^<]*)</a>', self.reserve)
            self.assertIsNotNone(link, url)
            tag = link.group(0)
            self.assertEqual(link.group(1), f'Reserve My {name}')
            self.assertIn(f'data-room="{name}"', tag)
            self.assertIn(f'data-price="{amount}"', tag)
            self.assertIn(f'aria-describedby="room-{key}"', tag)
            self.assertIn('target="_blank"', tag)
            self.assertIn('rel="noopener noreferrer"', tag)
            self.assertEqual(self.page.count(url), 1)

    def test_sections_follow_the_original_landing_page_order(self):
        ids = ['az-hero', 'journey', 'bloom', 'meet', 'venue', 'included', 'itinerary',
               'reserve', 'priority-list', 'questions', 'az-closing']
        positions = [self.page.index(f'id="{i}"') for i in ids]
        self.assertEqual(positions, sorted(positions))
        for i in ids:
            self.assertEqual(self.page.count(f'id="{i}"'), 1, i)

    def test_calls_to_action_point_to_booking(self):
        self.assertIn('<a class="announcement-link" href="#reserve">', self.page)
        self.assertIn('href="#reserve">Reserve</a>', self.page)
        self.assertIn('<a class="az-sticky" id="az-sticky" href="#reserve">', self.page)
        self.assertGreaterEqual(self.page.count('href="#reserve"'), 8)
        self.assertIn('href="/arizona-retreat.html#reserve">Reserve My Room</a>', self.home)

    def test_twelve_spot_limit_is_shown_consistently(self):
        for marker, end in [('<a class="announcement-link" href="#reserve">', '</a>'),
                            ('<section class="az-details"', '</section>'),
                            ('<section class="az-band"', '</section>'),
                            ('<div class="az-package-head">', '<div class="az-package-body">'),
                            ('<a class="az-sticky" id="az-sticky"', '</a>'),
                            ('<section class="section az-faq-section" id="questions"', '</section>')]:
            self.assertIn('12 spots', section(self.page, marker, end), marker)
        self.assertIn('How many guests will attend?', self.page)
        self.assertGreaterEqual(self.home.count('12 spots'), 3)
        for text in (self.page, self.home):
            self.assertEqual(set(re.findall(r'(\d+) (?:spots|guests)', text)), {'12'})

    def test_prices_match_everywhere_they_appear(self):
        faq = section(self.page, '<section class="section az-faq-section" id="questions"')
        self.assertIn('A single room is $5,500. A double room is $4,500 per person.', faq)
        self.assertIn('From $4,500 <small>per person</small>', self.page)
        self.assertIn('<strong>From $4,500 per person</strong>', self.page)
        self.assertIn('Single room $5,500 · Double room $4,500 per person', self.home)
        for html in (self.page, self.home):
            self.assertNotIn('$5,795', html)

    def test_countdown_targets_first_retreat_day_with_fallback(self):
        self.assertIn("Date.parse('2027-05-13T00:00:00-07:00')", self.page)
        self.assertIn('<p class="az-box-value" id="az-countdown-fallback">May 13, 2027</p>', self.page)
        self.assertIn('<div class="az-countdown" id="az-countdown" hidden aria-hidden="true">', self.page)

    def test_faq_covers_booking_travel_and_policy_questions(self):
        faq = section(self.page, '<section class="section az-faq-section" id="questions"')
        questions = re.findall(r'<summary>(.*?)</summary>', faq)
        self.assertGreaterEqual(len(questions), 10)
        for q in ('How do I reserve my spot?', 'What is the cancellation and refund policy?',
                  'What airport will I fly into?', 'Is airport transportation included?', 'Are meals included?'):
            self.assertIn(q, questions)

    def test_meet_section_uses_local_portrait(self):
        meet = section(self.page, '<section class="section az-meet" id="meet"')
        for src in re.findall(r'/src/arizona/dr-alicia-\d+\.jpg', meet):
            self.assertTrue((ROOT / src.lstrip('/')).is_file(), src)
        self.assertNotIn('data:image', meet)

    def test_no_stale_pre_registration_copy_or_em_dashes(self):
        for phrase in ('registration opens', 'Opening soon', 'before it opens to the public',
                       'January launch', 'booking-link', 'checkoutUrl', 'Now forming', 'planned setting'):
            self.assertNotIn(phrase, self.page)
            self.assertNotIn(phrase, self.home)
        visible = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', self.page, flags=re.S)
        self.assertNotIn('—', visible)

    def test_inline_script_and_config_match_module_copies(self):
        module = (ROOT / 'src/arizona-retreat.js').read_text()
        body = module.split("import { retreatConfig as config } from './retreat-config.js';\n", 1)[1].strip()
        self.assertIn(body, self.page)
        inline = re.search(r'const config = Object\.freeze\(\{(.*?)\}\);', self.page, re.S).group(1)
        config = (ROOT / 'src/retreat-config.js').read_text()
        config = re.search(r'Object\.freeze\(\{(.*?)\}\);', config, re.S).group(1)
        self.assertEqual(inline.strip(), config.strip())


if __name__ == '__main__':
    unittest.main()

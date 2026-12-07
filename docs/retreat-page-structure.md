# Arizona retreat page: structure taken from the original retreat site

On Dec 7, 2026 the Arizona page (`arizona-retreat.html`) was rebuilt on the
layout of Dr. Alicia's original Lovable landing page for the Costa Rica retreat
(<https://escapewithdralicia.lovable.app/>). That page was rendered in a browser
and read section by section; this table records what carried over.

| Original Costa Rica section | Arizona page | Notes |
| --- | --- | --- |
| Full-screen photo hero, gold pill badge, serif title, "Claim my spot" | `#az-hero` | CIVANA mountain-sunset photo; "Reserve My Spot" + "See the Experience" |
| Event strip: dates, venue, early-bird box, live countdown | `.az-details` | "From $4,500 per person" box replaces early bird; countdown to May 13, 2027 (Arizona time) |
| "From Pain to Peace" Before / During / After cards + CTA | `#journey` | Rewritten for the desert setting; claims limited to the published inclusions |
| (none) | `#bloom` | Existing BLOOM pillars, restyled as cards |
| Meet Dr. Alicia: photo, credentials, bio, stat tiles, quote, "20+ years" badge | `#meet` | Uses `src/arizona/dr-alicia-*.jpg` (crops of `src/dralicia-about.jpg`) |
| Six icon cards + "Real moments" photo strip | `#venue`, gallery, `#included` | Eight icon cards for the eight published inclusions |
| (schedule appeared only in the FAQ) | `#itinerary` | Existing day-by-day plan, restyled |
| Urgency band: spots, early bird, "Secure your spot" | `.az-band` | Shows "Only 12 spots" (capacity confirmed Dec 7, 2026; the guest count had been hidden since October) |
| "Choose Your Experience": sticky intro, tier cards, price table, pay buttons, info cards | `#reserve` | One package (no VIP tier); Single $5,500, Double $4,500 per person |
| "Not ready to pay in full?" retainer box | `#priority-list` | Arizona has no retainer; the priority list covers people not ready to pay |
| FAQ accordion + "Still have questions?" contact | `#questions` | 12 questions; contact is Yaya, not the Costa Rica discovery-call number |
| Closing CTA band | `#az-closing` | |
| (none) | `#az-sticky` | Phone-only booking bar between the hero and the booking sections |

Checkout clicks send a GA4 `begin_checkout` event (room name and price only).

## Not carried over

- **Live info sessions and the pop-up video.** No Arizona sessions or video exist.
- **VIP tier, $500 retainer, payment plans, early-bird coupon.** Only the two
  pay-in-full Teachable links exist for Arizona. The FAQ says rooms are
  currently paid in full.
- **"Past retreat attendee" testimonial.** Not verifiable; collect real quotes
  after the Costa Rica retreat (Dec 17–21, 2026) instead.
- **"500+ lives transformed" and "8 countries."** The homepage says 10,000+
  lives touched; the Arizona page follows the homepage.

## Confirm with the team before launch

1. **Refund policy.** The FAQ uses the Costa Rica policy: non-refundable;
   transfer to another attendee or credit toward a future retreat within one
   year; requests at least 45 days before the retreat (March 29, 2027).
2. **Credentials.** "PhD, LCSW", "20+ years of healing work", and
   "Healing Conversations" come from the original site.
3. **Double room.** Shown as $4,500 per person for two guests rooming together.
4. **Travel.** PHX "about 40 minutes" and CIVANA's paid shared/private transfers
   (booked 72 hours ahead) come from civanacarefree.com, checked Dec 7, 2026.

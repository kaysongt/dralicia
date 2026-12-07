# Arizona retreat launch status

## Website update

- Permanent homepage Arizona banner; both retreat editions are accessible on mobile and desktop.
- Arizona details and priority-list URL: https://draliciawatkins.com/arizona-retreat.html#priority-list
- Desert BLOOM Wellness Retreat, May 13–17, 2027 at CIVANA, Carefree, AZ. Event capacity: 12 guests.
- Capacity (confirmed Dec 7, 2026): **only 12 spots**. Shown in both announcement bars, the event strip, the urgency band, the package card, the booking bar, the FAQ and the homepage retreat feature. If the number changes or the retreat sells out, change them together.
- Price (confirmed by the retreat team, Dec 7, 2026): **Single Room $5,500; Double Room $4,500 per person.** Shown in the Arizona page’s “Choose your room” section (`#reserve`), the event strip and phone booking bar (“From $4,500”), the FAQ, and the homepage retreat feature. Change them together.
- Page layout follows the original retreat landing page; see `docs/retreat-page-structure.md` for the section map and the items to confirm before launch.
- Arizona contact: yaya@coachingwithdralicia.org, (503) 995-0491 (call). Yasmeen’s (832) 736-1443 stays in the site footer only.
- Existing Costa Rica dates, pricing, reservation links, appointment embeds, and shopping integrations are preserved.
- Both pages link to https://cozydigital.org.
- CIVANA in Carefree is the likely intended venue described as “Savannah” in the supplied notes, because its official meeting-space list includes Black Mountain Casita. Confirm the spelling and booked venue with the client. No package inclusions or exact retreat dates were invented.

## Current signup behavior — email request

The first/last-name/email form prepares an email addressed to the retreat contact already published on the site. The visitor must open and send the draft; no email is sent automatically, and no successful signup or saved position is claimed. The website does not collect contact data in analytics, query strings, browser storage, or GitHub.

Automated saving (Google Sheet + email to Yaya on every signup) is **ready but not deployed**. See `integrations/priority-list/README.md` for the prepared private Google Sheets/Apps Script backend. Before promoting automated signup, deploy it, reconcile prior email requests, configure `priorityListEndpoint` in the inline config of `arizona-retreat.html`, and verify a submission end to end. Never subtract interest-list entries from the 12 paid spaces.

## Teachable payment links — live on the site Dec 7, 2026

Supplied by Yasmeen. They take payment only; the team reserves each guest’s CIVANA room separately in the backend.

| Room | Price | Checkout link |
| --- | --- | --- |
| Single Room | $5,500 | https://coachingwithdralicia.teachable.com/purchase?product_id=6871992 |
| Double Room | $4,500 per person | https://coachingwithdralicia.teachable.com/purchase?product_id=6958895 |

The links are plain anchors in the `#reserve` section of `arizona-retreat.html` (no JavaScript toggle). Double-room guests each pay separately, then email Yaya their roommate’s name. The priority-list form follows the pricing section for visitors not ready to book.

**Before launch:** the Arizona Retreat product was still in draft on Dec 7, and both links returned 404 until Yasmeen switches it to Published on Teachable. After publishing, open each link and confirm the product name and price on the checkout page.

## Teachable — original setup notes (Sept 2026)

The connected browser's Teachable sign-in remained on Cloudflare security verification. No course, billing, enrollment, or payment settings were changed; no new checkout URL was obtained.

1. Duplicate the existing Costa Rica course through Courses → product menu → Duplicate. Name it **Arizona Wellness Retreat**. Replace Costa Rica content and dates; review copied files, curriculum, and notifications before publishing.
2. Create the pricing plan(s) at the price Dr. Alicia confirms. Configure its enrollment cap to **12** and enable the remaining-enrollment display. If adding additional plans, coordinate their caps so combined sales cannot exceed 12. A plan cap is not a school-wide inventory cap.
3. Identify the school's payment gateway. Legacy Teachable Pay uses Settings → Payments and BackOffice for BNPL. New Teachable Payments uses Sales → Payment Settings → Payment Methods; expanded methods depend on the Global bundle. Do not activate a paid add-on without checking its cost with the owner.
4. Check Klarna eligibility. Do not promise Afterpay on a purchase of this size: the documented limits are below the expected price range. Available financing is customer- and gateway-dependent.
5. Inspect actual checkout capabilities. Current official documentation marks custom checkout fields as **coming soon**, rather than generally available. Do not claim custom room/package intake has been added directly to billing. If unavailable, agree a supported pre-checkout intake flow and link records with the same purchase email.
6. Proposed intake fields, to confirm against actual packages: attendee full name; purchase email; package preference; room preference; roommate name if applicable; additional attendee name(s) if multiple attendees are permitted. Do not invent room categories or sell additional attendees without capacity handling.
7. Copy the new pricing-plan checkout URL. Verify product name, the confirmed total before any disclosed taxes, cap, intake, and payment methods. Do not make a real purchase as a test without authorization.
8. Done Dec 7, 2026: the two room checkout links are in the `#reserve` section of `arizona-retreat.html` (the old `checkoutUrl` setting was removed).

## Official references checked September 21, 2026

- [CIVANA meetings and Black Mountain Casita](https://www.civanacarefree.com/meetings/)
- [Duplicate a Teachable product](https://support.teachable.com/en/articles/11682483-duplicate-or-delete-a-product)
- [Pricing plans and checkout links](https://support.teachable.com/en/articles/11682476-price-your-products)
- [Enrollment caps](https://support.teachable.com/en/articles/11682481-enrollment-caps)
- [Legacy gateway BNPL limits](https://support.teachable.com/en/articles/11682551-buy-now-pay-later)
- [New gateway payment methods](https://support.teachable.com/en/articles/15627345-available-payment-methods-adaptive-pricing)
- [Checkout customization and planned custom fields](https://support.teachable.com/en/articles/15646496-customize-your-checkout-page)

## Verification

Backend tests run with `node --test integrations/priority-list/priority-list.test.cjs`. These use mocked Apps Script services and do not prove deployment, production email delivery, live form capture, Teachable checkout, or remaining-seat inventory. These external integrations need their own account-backed verification.

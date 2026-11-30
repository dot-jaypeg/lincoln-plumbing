# Lincoln Plumbing: emergency Google Ads campaigns (start Dec 2026)

Source: team call, 2026-11-30. Lincoln is getting leads that don't convert (no budget, poor credit).
These five campaigns go after people with an urgent problem who need the work done now.

Files in this folder, ready for Google Ads Editor (Account > Import > Paste text / From file):

- `emergency-keywords.csv`: 88 keywords (exact + phrase) and the shared negatives, per campaign
- `emergency-rsas.csv`: one responsive search ad per ad group (15 headlines, 4 descriptions, paths, final URL)

## Campaigns and landing pages

| Campaign | Landing page | Search intent |
|---|---|---|
| Lincoln, Search, Emergency Plumber | /emergency-plumbing | emergency plumber, 24 hour plumber, same day plumber, plumber open now |
| Lincoln, Search, Pipe Burst | /pipe-burst | burst pipe, pipe burst, broken pipe, water line break, emergency water leak |
| Lincoln, Search, Water Damage | /water-damage | water damage plumber, water leaking through ceiling, water leak damage |
| Lincoln, Search, Gas Leak | /gas-leak-repair | gas leak plumber, gas line repair, gas leak detection |
| Lincoln, Search, Emergency Leak Detection | /emergency-leak-detection | emergency leak detection, slab leak, hidden water leak |

All five pages are on www (same template and tracking as /toilet-overflow): GTM-KF82PPKL, noindex,
the paid call line shown as (909) 765-0236 (Google's preferred format) with `tel:+19097650236` links, the GHL lead form preselected to "Emergency / 24-7 Service".
No navigation off the page. The GoodLeap financing band is left off these pages on purpose (see below).

## Settings that improve lead quality

1. **Location: Presence only.** "People in or regularly in your included locations". Not "interest in".
2. **Networks: Search only.** Turn off Search Partners and Display Expansion. Most junk form fills come from there.
3. **Call conversions count at 90 seconds or longer**, so short and wrong-number calls don't teach Smart Bidding to find more of them.
4. **Household income (Audiences > Demographics):** observe for a week, then exclude or bid down the lower 50% if those leads don't book.
5. **Call assets on every campaign,** set up the same way as the live Lincoln campaigns, and a mobile bid increase. Emergency searchers call more than they fill forms.
6. **Negatives** (in the keyword CSV, campaign level): bargain and DIY terms (free, cheap, how to, home depot...), jobs and training, renters who can't approve work (apartment, landlord, tenant, renter), and off-topic gas searches (gas station, gas bill, socalgas).
7. **Bidding:** start on Maximize Conversions. Move to a target CPA after about 30 conversions.
8. **Best fix for "leads don't convert":** send booked and sold jobs back from GHL as offline conversions (by gclid), and bid on those. Then Google optimizes for paying customers instead of form fills. Needs CRO + GHL work; not in this build.

The first slugs, /emergency-plumber and /burst-pipe-repair, 301 to /emergency-plumbing and /pipe-burst
with the query string kept. /leak-detection stays the organic hub, so the leak ads use /emergency-leak-detection.

## Overlap with live campaigns

The leak detection keywords overlap the live /ga-leak-detection ad group. Before launch, either pause the
overlapping keywords there or add them as negatives in one of the two, so the campaigns don't bid against each other.

## Confirm before launch

- "#1 rated in SoCal" and "fastest response time" were asked for on the call. They're left out of the pages and ads
  until there's proof: Google Ads disapproves unverified superlatives, and the site standard bans invented ratings.
  If the client has a source (an award, or a Google rating vs competitors), add it and we'll put it in.
- Same-day service and 24/7 are promised everywhere. Confirm Lincoln can staff same-day emergency calls, nights included.
- No prices or trip fee are quoted. If the client wants a dispatch fee shown (it filters out price shoppers), get the number.
- Water damage: Lincoln is a plumber, not a restoration company. The page and ads sell stopping the leak, and the
  campaign blocks restoration, mold and drying searches. If the client partners with a restoration company, say so.
- Gas pages tell people with a strong gas smell to leave and call the gas company or 911 first. Keep that.

## His Hands

Per the call, His Hands gets the same set with its own name and phone. His Hands already has /emergency-plumbing/ on
lp.hishandsplumbingservices.com; pipe burst, water damage, gas leak and leak detection pages would be built in that repo.

#!/usr/bin/env python3
"""The legacy site's analytics/advertising tags, reproduced as they were installed.

Distribution:
  * Google Tag Manager, GA4 and Google Ads  -> every page
  * Meta Pixel                              -> every page (the legacy site had
                                               it on the paid LPs only)

Consumed by tools/build-legacy-lps.py and tools/build-legacy-all.py, and applied
to the hand-written pages in public/ by tools/apply-tracking.py.
"""

GTM_ID = 'GTM-NB7XCVVG'
# The paid landing pages run on their own container instead of GTM_ID.
# Same set as LP_SLUGS in build-legacy-lps.py — keep the two in step.
LP_GTM_ID = 'GTM-KF82PPKL'
LP_GTM_PAGES = {
    'ga-plumbing-services', 'sewer-lines', 'ga-tankless-water-heaters', 'ga-testimonials',
    'ga-water-heater', 'ga-about-us', 'ga-contact', 'drain-cleaning',
    'ga-garbage-disposal-services', 'hydrojetting', 'ga-leak-detection', 'toilet-overflow',
    'drain-cleaning-special', 'lp-job-ad',
    # Emergency Google Ads campaign LPs (EMERGENCY_SLUGS in build-legacy-lps.py), Dec 2026.
    'emergency-plumbing', 'pipe-burst', 'water-damage', 'gas-leak-repair',
    'emergency-leak-detection',
    # Email-campaign offer pages (EMAIL_SLUGS in build-legacy-lps.py). Not in
    # LP_SLUGS, since they show the email line, but tracked like any other LP.
    'holiday-plumbing-prep', 'water-heater-checkup', 'plumbing-checkup', 'refer-a-neighbor',
}


def gtm_id(slug=None):
    return LP_GTM_ID if slug in LP_GTM_PAGES else GTM_ID


# LPs that load LP_GTM_ID with the tag Google sent on 2026-11-03, verbatim, in
# place of the standard GTM snippet. The container carries their Google Ads
# (AW-16721660937) and GA4 (G-V31B5WPEKM), so these pages have no hard-coded
# Google tags: no GA4_ID, no LP_ADS_CALL_CONFIGS. They do carry the Call from
# Ads event snippet (added 2026-11-11 on request), but without its own gtag.js
# loader or AW config: call_click(page, gtm_tag=True).
LP_GTM_TAG_PAGES = {'toilet-overflow', 'ga-plumbing-services',
                    # Emergency campaign LPs: same tag, sent again 2026-11-30.
                    'emergency-plumbing', 'pipe-burst', 'water-damage', 'gas-leak-repair',
                    'emergency-leak-detection'}


def gtm_snippet(slug=None):
    if slug in LP_GTM_TAG_PAGES:
        return f'''<!-- Google Tag Manager -->
<script async src="https://www.googletagmanager.com/gtm.js?id={LP_GTM_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<!-- End Google Tag Manager -->'''
    return f'''<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{gtm_id(slug)}');</script>
<!-- End Google Tag Manager -->'''


# Google Ads call line each paid LP shows. GTM-KF82PPKL owns call tracking on the
# LPs: it has one "Calls from Website" tag per line, and each must fire only
# where its own line is shown. So the LPs publish their line to the dataLayer as
# `call_line` (the GTM triggers key on it) and remember it in localStorage, so
# the shared /thank-you page the GHL form redirects to can show - and report -
# the line of the LP the lead came from. Keep in step with LP_PHONE /
# LP_OWN_LINE in build-legacy-lps.py and CALL_LINES in public/thank-you.html.
LP_CALL_LINE = '909-765-0236'
LP_CALL_LINES = {
    # Email campaigns' line (EMAIL_PHONE in build-legacy-lps.py), given 2026-11-03.
    # GTM-KF82PPKL has no call tag for it yet.
    'holiday-plumbing-prep': '909-766-9716',
    'water-heater-checkup': '909-766-9716',
    'plumbing-checkup': '909-766-9716',
    'refer-a-neighbor': '909-766-9716',
    # Meta hiring funnel's own line, given 2026-11-18. GTM-KF82PPKL has no call
    # tag for it yet.
    'lp-job-ad': '909-769-0563',
}


def call_line(slug=None):
    return LP_CALL_LINES.get(slug, LP_CALL_LINE)


# Hard-coded Google Ads call configs that Google asked for on individual LPs, on
# top of GTM-KF82PPKL. Each page swaps only its own line.
LP_ADS_CALL_CONFIGS = {
    'ga-plumbing-services': ('AW-16721660937/BQtCCIjq9NUcEImYwaU-', '(909)765-0236'),
}


GA4_ID = 'G-XL9X7ZMQ2J'
ADS_ID = 'AW-16721660937'
ADS_CALL_LABEL = 'AW-16721660937/BQtCCljq9NUcElmYwaU-'
# Google Ads swaps this number wherever it appears on the page. It is the LPs'
# call-tracking line, but the LPs no longer carry these hard-coded configs (see
# head()): their call tracking is in GTM-KF82PPKL. On the organic pages, which
# show the main line, this config is a no-op.
ADS_CALL_NUMBER = '(909)765-0236'
# Conversion label for the main organic line (909-780-0887), shown site-wide.
MAIN_CALL_LABEL = 'AW-16721660937/oj6tCMzeopcdEImYwaU-'
MAIN_CALL_NUMBER = '(909)780-0887'
# Conversion label for the Google Business Profile tracking line. This number
# isn't shown anywhere on the site - it's what GBP itself displays - so the
# config is just there to record conversions, with no number swap to fire.
GBP_CALL_LABEL = 'AW-16721660937/yy13COq3mpcdEImYwaU-'
GBP_CALL_NUMBER = '(909)675-1272'
META_PIXEL_ID = '1083376654248929'
# Meta standard event a page reports on load, after PageView. Empty since
# /meta-thank-you (SubmitApplication) was retired on 2026-11-18: /thank-you is
# the site's one thank-you page.
META_PAGE_EVENTS = {}
# "Call from Ads" click-to-call conversion. Google's event snippet, verbatim, on
# every page; a click on any tel: link reports it. Unlike the phone_conversion_number
# configs above it swaps no numbers.
CALL_CLICK_LABEL = 'AW-16721660937/93JoCN-UkfIaEImYwaU-'

HEAD_MARKER = '<!-- tracking:head -->'
BODY_MARKER = '<!-- tracking:body -->'
CALL_CLICK_START = '<!-- tracking:call-click -->'
CALL_CLICK_END = '<!-- /tracking:call-click -->'


def call_click(page, gtm_tag=False):
    """The "Call from Ads" block for a page whose other markup is `page`.

    With gtm_tag=True (tracking.LP_GTM_TAG_PAGES) the page's Google Ads tag is
    loaded by GTM, so only the event snippet is emitted: adding gtag.js and the
    AW config here would load the Google tag a second time.

    The event snippet needs gtag() and a configured AW-16721660937 on the page,
    so whichever of those `page` lacks is added in front of it: /thank-you and
    /lp-door-hangers have no Google tag at all, most LPs load only GA4, and the
    organic pages configure only the call labels."""
    tag = ''
    if gtm_tag:
        pass
    elif 'function gtag(' not in page:
        tag += '''  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
'''
    if not gtm_tag and f"gtag('config', '{ADS_ID}')" not in page:
        tag += f"  gtag('config', '{ADS_ID}');\n"
    if gtm_tag:
        pass
    elif f'gtag/js?id={ADS_ID}' not in page:
        tag = f'<script async src="https://www.googletagmanager.com/gtag/js?id={ADS_ID}"></script>\n' \
            + (f'<script>\n{tag}</script>\n' if tag else '')
    elif tag:
        tag = f'<script>\n{tag}</script>\n'
    if tag:
        tag = '<!-- Google tag (gtag.js) - Google Ads -->\n' + tag
    return f'''{CALL_CLICK_START}
{tag}<!-- Event snippet for Call from Ads conversion page
In your html page, add the snippet and call gtag_report_conversion when someone clicks on the chosen link or button. -->
<script>
function gtag_report_conversion(url) {{
  var callback = function () {{
    if (typeof(url) != 'undefined') {{
      window.location = url;
    }}
  }};
  gtag('event', 'conversion', {{
      'send_to': '{CALL_CLICK_LABEL}',
      'event_callback': callback
  }});
  return false;
}}
</script>
<script>
  // Report every tel: click, leaving the browser to dial as normal.
  document.addEventListener('click', function (e) {{
    if (e.target.closest && e.target.closest('a[href^="tel:"]')) gtag_report_conversion();
  }});
</script>
{CALL_CLICK_END}'''


def head(slug=None):
    """Everything that went in <head>, in the legacy site's order."""
    if slug in LP_GTM_PAGES:
        # Call tracking on the LPs is GTM-KF82PPKL's job (see LP_CALL_LINES).
        # The hard-coded configs below would swap (909)765-0236 on every LP
        # regardless of GTM's triggers, so the LPs only publish their line.
        ads = f'''<!-- Google Ads call line -->
<script>
  window.dataLayer = window.dataLayer || [];
  dataLayer.push({{'call_line': '{call_line(slug)}'}});
  try {{ localStorage.setItem('call_line', '{call_line(slug)}'); }} catch (e) {{}}
</script>
'''
        if slug in LP_ADS_CALL_CONFIGS:
            label, number = LP_ADS_CALL_CONFIGS[slug]
            ads += f'''<!-- Google tag (gtag.js) - Google Ads -->
<script async src="https://www.googletagmanager.com/gtag/js?id={ADS_ID}"></script>
<script>
  gtag('config', '{ADS_ID}');
  gtag('config', '{label}', {{
    'phone_conversion_number': '{number}'
  }});
</script>
'''
    else:
        ads = f'''<!-- Google Ads -->
<script async src="https://www.googletagmanager.com/gtag/js?id={ADS_ID}"></script>
<script>
  gtag('config', '{ADS_CALL_LABEL}', {{
    'phone_conversion_number': '{ADS_CALL_NUMBER}'
  }});
  gtag('config', '{MAIN_CALL_LABEL}', {{
    'phone_conversion_number': '{MAIN_CALL_NUMBER}'
  }});
  gtag('config', '{GBP_CALL_LABEL}', {{
    'phone_conversion_number': '{GBP_CALL_NUMBER}'
  }});
</script>
'''
    google = f'''<!-- Google tag (gtag.js) - GA4 -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());

  gtag('config', '{GA4_ID}');
</script>
{ads}'''
    if slug in LP_GTM_TAG_PAGES:
        google = f'''<!-- Google Ads call line -->
<script>
  window.dataLayer = window.dataLayer || [];
  dataLayer.push({{'call_line': '{call_line(slug)}'}});
  try {{ localStorage.setItem('call_line', '{call_line(slug)}'); }} catch (e) {{}}
</script>
'''
    else:
        google += call_click(google) + '\n'
    event = META_PAGE_EVENTS.get(slug)
    lead = f"\nfbq('track', '{event}');" if event else ''
    out = f'''{HEAD_MARKER}
{google}{gtm_snippet(slug)}
<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '{META_PIXEL_ID}');
fbq('track', 'PageView');{lead}
</script>
<!-- End Meta Pixel Code -->'''
    return out


def body(slug=None):
    """Everything that went immediately after <body>."""
    out = f'''{BODY_MARKER}
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={gtm_id(slug)}"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id={META_PIXEL_ID}&ev=PageView&noscript=1" /></noscript>'''
    if slug in META_PAGE_EVENTS:
        out += f'''
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id={META_PIXEL_ID}&ev={META_PAGE_EVENTS[slug]}&noscript=1" /></noscript>'''
    return out

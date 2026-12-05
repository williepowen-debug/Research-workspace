# Read: JPMorgan — Asia Technology: Key Takeaways from the Expert Call on Recent Trends in the AI Computing Power Leasing Market

- Finished (UTC, from `date -u`): 2026-12-05T22:57:06Z
- Reading helper for WALTER; read-only; nothing graded.
- **Page read: NO.** No line below is P. Every line is S: it comes from a search engine's summary of the search results for this article's own pages (moomoo `news/post/1006554302`, Futu `en/post/1006375160`), not from the article text. The search engine wrote that summary, so the wording may be paraphrased and the attribution may be wrong. Treat every figure as unverified until someone reads the page.

## URLs tried

| URL | Result |
|---|---|
| Google News link (the `CBMiqAFB...` link from the brief) | HTTP 200; a 15-character "Google News" stub with no redirect to the publisher |
| https://news.futunn.com/en/post/1006375160/jpmorgan-asia-technology-key-takeaways-from-the-expert-call-on | WebFetch: HTTP 200 with a 10-character "Document" stub (the page builds its text in the browser). One curl with the plain client name: 302 to `https://www.futunn.com/403`, page text "403 访问频繁，请稍后重试" ("too many visits, please try again later"). **Block page with a message, so the site is stopped.** |
| https://www.moomoo.com/hans/news/post/1006554302 (Simplified Chinese copy) | WebFetch: HTTP 200 with a 10-character "Document" stub, no body. Not tried again, because moomoo belongs to the same company as futunn, which had just blocked us. |

Copies found by search but not read: moomoo Traditional Chinese `https://www.moomoo.com/hant/news/post/1006554302`. The search summary also names 格隆汇 (Gelonghui) as a republisher, but searching Gelonghui found no copy.

## What the search summary says the article contains (all S)

| Point | What the summary says (attributed to this article) | P/S |
|---|---|---|
| Article / note date | JPMorgan's Asia-Pacific equity research team published the takeaways on **2026-12-02**. The collected item is dated 2026-12-03 11:22 GMT (Futu repost). | S |
| Expert-call date | Not given in the summary; only the 12-02 publication date | S |
| Expert | **Steve Hou, Head of Research at Silicon Data** (a GPU rental-price index provider) | S |
| B200 rental price | "据Silicon Data数据，11月B200现货利率较5月+28%" = per Silicon Data, the **November B200 spot rate was +28% vs May**. **Short-term contract prices rose more than medium and long-term contracts.** No $/GPU-hour level is in the summary. | S |
| Why rents rose (expert) | Higher GPU rents may reflect **tighter financing for small AI start-ups** more than strong demand | S |
| Older GPUs | Even as B200 and B300 supply rises, **rental prices for older GPUs have not clearly worsened**, and **A100 prices have recovered since October** | S |
| Southeast Asia and export rules / resale | Silicon Data's index shows no clear price change, but its sister company **Compute Exchange shows clearly more GPU capacity offered for resale, possibly from earlier Chinese buyers** | S |
| Residual value / financing | **Nvidia is working with partners such as Compute Exchange to guarantee the residual value of the hardware**, which could improve terms for loans secured on GPUs | S |
| Training vs inference (expert) | Demand on small clusters is still mostly **inference**. Spending on training may signal high expectations for model improvement. | S |
| Token price vs GPU rent | A **token price index has fallen continuously since June 26** while GPU rents rose, widening the "squeeze spread". The market worries about AI-lab margins and how compute demand is being paid for (a doubt about the Jevons-paradox argument). | S |
| Market covered | Global rental-index view, with a Southeast Asia / China resale angle. The summary does not state the scope. | S |
| JPMorgan's view vs the expert's | The summary frames most points as the **expert's** view (Silicon Data data). It gives no separate JPMorgan house view for this note. | S |
| Shortage / oversupply / cancellations / non-payment | Only the resale-capacity increase (Compute Exchange) and the start-up financing squeeze above. Nothing on cancellations, delays or customers failing to pay. | S |

**Not this article:** the same search summary also cited a **separate JPMorgan note dated 2026-11-22**. It says a new Commerce Department export-control rule (Bureau of Industry and Security) would require a licence to sell high-performance GPUs to Southeast Asian cloud providers, and JPMorgan estimates it could cut near-term GPU demand by about **15–20%**. This comes from a different note and is listed only so it is not confused with this one.

## Refused, not retried
- **futunn.com**: one plain-name curl was redirected to its `/403` block page, which says "访问频繁，请稍后重试" ("too many visits, please try again later"). Stopped there, with no browser-style try, because the page carries a message and so is not a bare 403. Earlier, WebFetch got only an empty stub (HTTP 200, no refusal).
- **moomoo.com**: not refused. WebFetch got an empty "Document" stub. Not retried with another tool, because it is the same company as futunn.

## Not found
- The article body itself, and any figure stated in dollars per GPU-hour, per month or per rack
- H100, H200 and Huawei Ascend prices; utilisation; contract lengths; payback periods; lease or financing terms beyond the residual-value guarantee; named companies' capex or order changes
- The exact date of the expert call
- Any line that separates JPMorgan's own view from the expert's
- Note: Silicon Data's own blog posts on B200 rents came up in the searches. They are **not** used here, per the brief (no figures from other articles).

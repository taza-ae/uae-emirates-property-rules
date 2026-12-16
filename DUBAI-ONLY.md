# A Dubai rule, not a UAE rule

Guides, chatbots and even agents often take a Dubai rule and apply it to the whole country. Property in the UAE is mostly
governed by each emirate, so most of these do not carry over. Each line below says what Dubai does, what the other
emirates do instead, and links to the table where every cell has its official source.

*Information from public sources, not legal advice. The Arabic text of a law and the authority's own page prevail.*

| Said as if it were UAE-wide | It is Dubai's rule. Elsewhere | Table |
|---|---|---|
| "The transfer fee is 4%." | Dubai: 4%, split 2% + 2% by default. Abu Dhabi charges 2% (split equally), Umm Al Quwain 2% (seller or buyer), Ras Al Khaimah 4% (2% + 2%), Ajman 2% for UAE/GCC buyers and 3% plus an ownership fee for others, Sharjah seller 1% and buyer 2% or 4% by nationality. Fujairah's rate was not found in an official source. | [Sale fee](TABLE.md#fee-to-register-a-sale) |
| "Mortgage registration is 0.25%." | Dubai: 0.25%. Abu Dhabi 0.1% (capped at AED 1 million), Sharjah 0.05% plus AED 500, Ajman 0.5% (minimum AED 1,000), Umm Al Quwain 1%, Ras Al Khaimah 0.1%. | [Mortgage fee](TABLE.md#fee-to-register-a-mortgage) |
| "Rent rises follow the RERA rent index: 0 to 20%." | The index bands are Dubai's Decree 43/2013. Abu Dhabi: 0%, frozen since 3 June 2026. Fujairah: at most 5%. Ajman: nothing for 3 years, then up to 20%. Sharjah: nothing for 3 years, then up to market rent with no fixed percentage. Ras Al Khaimah: no statutory cap found. | [Rent increase](TABLE.md#rent-increase-at-renewal) |
| "The landlord must give 90 days' notice to change the rent." | Dubai: 90 days. Abu Dhabi: 2 months for homes, 3 for other uses. Ajman and Fujairah: 2 months. Sharjah's 2024 law sets no period. | [Notice](TABLE.md#notice-to-change-the-rent-or-terms) |
| "Eviction for own use needs 12 months' notice by notary." | Dubai: 12 months, by notary or registered mail. Abu Dhabi: 6 months. Fujairah: 5 months. Sharjah and Ajman: 3 months. | [Eviction notice](TABLE.md#notice-to-end-a-lease-for-the-owners-reasons) |
| "Register the lease on Ejari." | Ejari is Dubai's system. Abu Dhabi uses Tawtheeq (through Dari); Sharjah, Ajman, Ras Al Khaimah and Fujairah attest leases at the municipality, for a fee of 2% to 5% of the rent where a rate was found. | [Lease registration](TABLE.md#registering-a-tenancy-contract) |
| "Go to the Rental Dispute Centre." | The RDC is part of the Dubai Land Department. Abu Dhabi: rental committees of the Judicial Department. Sharjah: Rental Disputes Centre of the municipality (since 2024). Ajman: Rental Disputes Settlement Centre (since February 2026). Ras Al Khaimah and Fujairah: rental disputes committees. | [Disputes](TABLE.md#rent-disputes-go-to) |
| "Property is registered with the DLD." | The DLD registers Dubai only. Abu Dhabi: ADREC (Dari). Sharjah: Real Estate Registration Department. Ajman: ARRA. Umm Al Quwain: Land and Property Department. Ras Al Khaimah and Fujairah: the municipality. | [Register](TABLE.md#property-register) |
| "Foreigners can buy freehold in designated areas." | True in Dubai and, since 2019, in Abu Dhabi's investment zones, and since 2022 in approved Sharjah projects (at most 50% of units). Umm Al Quwain's law speaks of floors without the land; Ras Al Khaimah bars non-GCC buyers except in areas the Ruler designates; Ajman limits them to areas set by Amiri Decree. | [Ownership](TABLE.md#who-may-own-and-where) |

## What does apply everywhere

A few property rules are federal and are the same in all seven emirates. They are in [`data/records/uae.json`](data/records/uae.json):

- **Mortgage caps** come from the Central Bank of the UAE: an expatriate's first home up to 80% of the value (70% above AED 5 million), a second home 60%, off-plan 50%.
- **The Golden Visa through property** is a federal route: a property worth at least AED 2 million. Official pages disagree on its length (u.ae says 5 years, the Dubai Land Department and GDRFA say 10).
- **Who may own** is not set federally: the UAE government portal itself sends readers to each emirate.

Taza works in the Dubai property market (lettings, management and sales). Dubai is treated here like every other row,
drawbacks included.

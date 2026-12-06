---
date: 2026-12-01
authors: [DaUltraMarine]
description: >
  Our monthly Transparency Reports, containing our monthly donations and summarising the progress our staff team has made recently.
search:
  boost: 0.5

---

# December 2026
<!-- more -->
### Donation Breakdown
**Breakdown Between 1st Of November - 31st Of November:**

Costs/Donations |      $
---|---
Monthly Paypal Donations [^1]| $3.53
Monthly Patreon Donations [^1]| $113.32
Total Donations (Month)| $116.85
Existing Rollover Donations| $910.12
---|---
Dedicated Hetzner Server Cost [^2] | -$129.18
---|---
**Remaining Donation Funds** [^3]   |  **$897.79**

[Backblaze](./../../../documentation/minecraft/server-architecture.md#backups) costs in November were $12.13. This expense is currently not paid for via the server donation funds.

---

### State of the Slab

**Current staff tasks being tracked as of 1st November 2026:** [^4] [^5]

![State of the Slab December 2026](../../../assets/images/kanban/2026/December-light.png#only-light "State of the Slab December 2026")
![State of the Slab December 2026](../../../assets/images/kanban/2026/December-dark.png#only-dark "State of the Slab December 2026")

**Here's a recap of the staff team actions throughout the last month:**

- We fixed a hole in the world on map.slabserver.org, which was caused by our Minecraft 26.3 worldborder expansion.
- We made some minor bugfixes to our InvisItemFrames plugin, to address an edge case that was discovered.
- We made some minor improvements to our SimpleServerSender plugin, to make it easier to maintain and add new servers in the future.
- We added the Relay server to our [Server Architecture](../../../documentation/minecraft/server-architecture.md#relays) documentation.
- We updated the `!phobia` Discord command to include trigger warnings, and added `!phobias`, `!trigger`, `!triggers`, and `!tw` as aliases.
    - If you need to have any phobias or trigger warnings added to the list, please reach out to us on Discord via Chester.
- We've bolstered our startup procedure for our Survival servers to better recover from a dedicated server restart/crash, fixing a race condition between the servers and the databases.
- We've been making several improvements to the plugins we manage and our internal tools, as preparation for both Minecraft 26.4 and the upcoming 27.x releases. We'll have more to share on this soon!

---

### Server Donation Links
Paypal: [https://slabserver.org/paypal](https://slabserver.org/paypal)

Patreon: [https://slabserver.org/patreon](https://slabserver.org/patreon)

---

[^1]: Donation amounts shown reflect the amounts received after transaction fees charged by [PayPal](https://www.paypal.com/webapps/mpp/paypal-fees) and [Patreon](https://www.patreon.com/pricing).
[^2]: The dedicated server hosts our game servers, databases, and bots. See [Server Architecture](../../../documentation/minecraft/server-architecture.md) for more details.
[^3]: Unless otherwise disclosed, this will always be put forward towards next months server costs, and displayed in `Existing Rollover Donations` within the Transparency Report.
[^4]: We will not show items from the kanban board that contain sensitive tasks and information, or are [draft issues](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project#creating-draft-issues).
[^5]: The [Priority](../../../assets/images/kanban/Priority.png) and [Size](../../../assets/images/kanban/Size.png) labels are a rough estimate of the work involved, and are purely assigned based on vibes.</sup>

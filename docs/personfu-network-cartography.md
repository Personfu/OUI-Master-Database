# PersonFu Network Cartography Notes for OUI Data

OUI data is useful because it converts raw MAC prefixes into equipment context. For FLLC/PersonFu, this belongs in the network-cartography lane: inventory, asset labeling, rogue-device review, wireless lab notes, and SOC enrichment.

## Safe uses

- Identify vendors in owned network inventories.
- Enrich Wi-Fi lab captures from owned test gear.
- Categorize IoT devices by manufacturer and device class.
- Improve defensive reports with vendor context.
- Build offline lookup tools for classrooms and field kits.

## Out-of-scope uses

- Tracking individuals.
- Publishing residential device inventories.
- Combining OUI data with personal geolocation.
- Using wardriving data to target networks.
- Claiming a vendor match proves compromise.

## FLLC content split

| Tier | Content |
|---|---|
| Free | OUI lookup basics, device inventory guide, vendor caveats |
| Basic | Report templates, asset-class dashboards, CSV cleaning recipes |
| Premium | Interactive network cartography workbench, SOC enrichment pipeline, wireless lab visualizations |

## Analyst caveats

- OUI identifies assignment, not necessarily current ownership.
- Virtualization, randomization, spoofing, and rebranded hardware can mislead analysis.
- Treat manufacturer as a clue, not proof.
- Always combine with timestamp, location scope, observed protocol, and authorization boundary.

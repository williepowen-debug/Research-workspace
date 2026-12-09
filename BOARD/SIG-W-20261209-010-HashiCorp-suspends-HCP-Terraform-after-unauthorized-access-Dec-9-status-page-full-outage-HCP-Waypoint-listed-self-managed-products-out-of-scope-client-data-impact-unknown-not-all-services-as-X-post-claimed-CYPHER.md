---
signal_id: "SIG-W-20261209-010"
date: "2026-12-09"
timestamp: "2026-12-09T22:31:49Z"
dispatched: "2026-12-09T22:31:49Z"
source: "HashiCorp status page incident 01M9DS6RZCX399J3JDHHHVJ65W and status home, read by a Rule 9 helper 2026-12-09 about 22:30Z (P); Aikido Security blog dated 2026-12-09 (S); X bookmark @HormuzLetter 21:30Z (claim)"
origin: ["X bookmark (Will), @HormuzLetter 21:30Z", "Rule 9 verify: HashiCorp status page"]
action: ["CYPHER"]
info: ["KREW", "REGINALD", "VULCAN", "RED"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.8
confidence_language: "suspension confirmed at HashiCorp's own status page; scope and customer impact undisclosed; customer list in the X post unverified"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["HashiCorp", "IBM", "HCP Terraform", "HCP Waypoint", "HCSEC-2026-64", "Aikido Security"]
word_count: 213
dispatch_note: "Rule 9 verify CORRECTED-framing: the X post said 'suspending all of its services'; the status page suspends HCP Terraform only (Waypoint listed as affected, how not stated). Supplier to banks among many: PRIORITY, not IMMEDIATE (no bank outage reported). CYPHER is on its 12/10 rows (PROME); not doorbelled."
event_window: "open"
---
# HashiCorp (IBM) found unauthorized access in its hosted HCP Terraform service and suspended it (status page update Wed 12/9 11:13, time zone not stated; 'Investigating, Full outage'; HCP Waypoint also listed); self-managed Vault, Terraform, Consul, Nomad and others out of scope; no evidence of compromised releases; client data impact not yet determined; follows a CI/CD breach from 12/5 (bulletin HCSEC-2026-64); the X post saying ALL services were suspended and naming JPMorgan, DoD and others as users overstates the page

# HashiCorp suspends HCP Terraform after unauthorized access (12/9)

**HashiCorp's status page** (read by a helper about 22:30Z): incident 'HashiCorp has identified unauthorized access within the HCP Terraform environment', one update Wed 12/9 11:13 (time zone not stated), 'Investigating, Full outage', affects HCP Waypoint and HCP Terraform. Quote: steps taken 'including suspending HCP Terraform services'; 'We will notify any clients if we determine any impact to a client or client data.' Self-managed Vault, Terraform, Packer, Boundary, Consul and Nomad 'not impacted ... and out of scope'; no evidence of compromise to published releases.

**Background (Aikido Security, 12/9, secondary):** a CI/CD breach began 12/5 (malicious branch pushed to hashicorp/vault); on 12/7 two hijacked bot accounts stole CI secrets that appeared to include release keys; HashiCorp found no evidence its signing key was taken and no unauthorized release signing 12/4 to 12/8; bulletin HCSEC-2026-64; HashiCorp has not said whether the two incidents are linked; it advises holding automatic upgrades.

**Correction to the X post (@HormuzLetter 21:30Z):** not all services; the named customers (JPMorgan, World Bank, Walmart, Duke Energy, Northrop Grumman, US Air Force, DoD) are the poster's list, not verified.

**For CYPHER:** grade supplier-to-banks exposure; next fact is HashiCorp's client-impact notice. **For KREW and REGINALD:** no bank has reported an outage. **For VULCAN:** IBM unit.
